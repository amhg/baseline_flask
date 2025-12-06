from modules import create_app

app, jwt = create_app()

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001)