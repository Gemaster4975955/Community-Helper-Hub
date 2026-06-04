from flask import Flask, render_template

# Import blueprints from Backend/routes
from Backend.routes.emergency import emergency_bp
from Backend.routes.alerts import alerts_bp
from Backend.routes.community import community_bp
from Backend.routes.events import events_bp
from Backend.routes.news import news_bp
from Backend.routes.traffic import traffic_bp
from Backend.routes.transit import transit_bp
from Backend.routes.weather import weather_bp


def create_app():
    app = Flask(
        __name__,
        template_folder="templates"   # templates is outside Backend
    )

    # Register all blueprints
    app.register_blueprint(emergency_bp)
    app.register_blueprint(alerts_bp)
    app.register_blueprint(community_bp)
    app.register_blueprint(events_bp)
    app.register_blueprint(news_bp)
    app.register_blueprint(traffic_bp)
    app.register_blueprint(transit_bp)
    app.register_blueprint(weather_bp)

    @app.get("/")
    def home():
        return render_template("index.html")

    @app.get("/module/<name>")
    def module_page(name):
        return render_template("module.html", module=name)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)