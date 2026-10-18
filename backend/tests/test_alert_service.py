from sqlmodel import Session, select

from app.models.Telemetry import Telemetry
from app.models.Alert import Alert
from app.services.alert_service import evaluate_telemetry


def test_critical_alert_is_generated():
    from app.main import engine

    with Session(engine) as session:
        telemetry = session.exec(
            select(Telemetry)
            .where(Telemetry.sensor_id == 7)
            .where(Telemetry.value >= 290)
            .limit(1)
        ).first()

        assert telemetry is not None

        alert = evaluate_telemetry(telemetry, session)

        assert alert is not None
        assert alert.severity == "critical"
        assert alert.telemetry_id == telemetry.id
        assert "critical threshold" in alert.message

        saved_alert = session.get(Alert, alert.id)

        assert saved_alert is not None
        assert saved_alert.severity == "critical"