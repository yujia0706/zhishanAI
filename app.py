from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

# 你的讯飞密钥
APPID = "26699577"
APIPassword = "OIjJidqnZyOdAlMvJwSe:plYIidCvJsMlXKpRttvF"

@app.route('/')
def index_html():
    return open("index.html", "r", encoding="utf-8").read()

@app.route('/api/chat', methods=["POST"])
def chat():
    try:
        data = request.get_json()
        system_text = data.get("system", "")
        user_text = data.get("user", "")

        url = "https://spark-api-open.xf-yun.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {APIPassword}",
            "Content-Type": "application/json; charset=utf-8"
        }

        messages = []
        if system_text:
            messages.append({"role": "system", "content": system_text})
        messages.append({"role": "user", "content": user_text})

        payload = {
            "model": "lite",
            "messages": messages
        }

        res = requests.post(url, headers=headers, json=payload, timeout=30)
        print("讯飞原始返回：", res.text)

        res_json = res.json()
        if "choices" in res_json:
            ans = res_json["choices"][0]["message"]["content"]
            return jsonify({"content": ans})
        elif "error" in res_json:
            return jsonify({"content": f"⚠️ 讯飞报错：{res_json['error'].get('message', '未知错误')}"})
        else:
            return jsonify({"content": f"❌ 接口异常：{res_json}"})

    except Exception as e:
        return jsonify({"content": f"程序异常：{str(e)}"})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8888, debug=True)