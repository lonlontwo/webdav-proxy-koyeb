from flask import Flask, request, Response
import requests
import os

app = Flask(__name__)

@app.route('/', defaults={'path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE', 'PROPFIND', 'MKCOL', 'COPY', 'MOVE', 'OPTIONS'])
@app.route('/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE', 'PROPFIND', 'MKCOL', 'COPY', 'MOVE', 'OPTIONS'])
def proxy(path):
    # 處理 CORS preflight
    if request.method == 'OPTIONS':
        return Response('', headers={
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': '*',
            'Access-Control-Allow-Headers': '*',
        })
    
    # 獲取目標 URL
    target_url = request.args.get('url', '')
    if not target_url:
        return 'Koyeb WebDAV Proxy Ready', 200
    
    # 如果有 path，加到 URL 後面
    if path:
        target_url = target_url.rstrip('/') + '/' + path
    
    # 準備 headers（移除會導致問題的 headers）
    proxy_headers = {}
    skip_headers = ['host', 'origin', 'referer', 'connection', 'content-length']
    
    for key, value in request.headers:
        if key.lower() not in skip_headers:
            proxy_headers[key] = value
    
    try:
        # 轉發請求到目標伺服器
        resp = requests.request(
            method=request.method,
            url=target_url,
            headers=proxy_headers,
            data=request.get_data(),
            allow_redirects=False,
            stream=True,
            timeout=300  # 5分鐘超時，支援大檔案
        )
        
        # 準備回應 headers
        response_headers = []
        for key, value in resp.headers.items():
            # 跳過某些 headers
            if key.lower() not in ['transfer-encoding', 'connection']:
                response_headers.append((key, value))
        
        # 添加 CORS headers
        response_headers.append(('Access-Control-Allow-Origin', '*'))
        response_headers.append(('Access-Control-Allow-Headers', '*'))
        response_headers.append(('Access-Control-Expose-Headers', '*'))
        
        # 返回回應（使用 stream 支援大檔案）
        return Response(
            resp.iter_content(chunk_size=8192),
            status=resp.status_code,
            headers=response_headers
        )
        
    except requests.exceptions.Timeout:
        return Response('Request timeout', status=504, headers={'Access-Control-Allow-Origin': '*'})
    except Exception as e:
        return Response(f'Proxy Error: {str(e)}', status=500, headers={'Access-Control-Allow-Origin': '*'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    app.run(host='0.0.0.0', port=port, threaded=True)
