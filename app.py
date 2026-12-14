from helpers.application import app
from helpers.enviroment import enviroment
from helpers.api import api

api.init_app(app)


def main(arg=[]):
    host = enviroment.get("API_HOST", "127.0.0.1")
    port = int(enviroment.get("API_PORT", enviroment.get("PORT", 5000)))
    app.run(host=host, port=port, debug=True)


if __name__ == '__main__':
    main()
