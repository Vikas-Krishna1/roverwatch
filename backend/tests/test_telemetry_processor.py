from app.ingestion.telemetry_processor import parse_rad_row


def test_parse_rad_row_extracts_temperature():
    fields = ["0"] * 39

    fields[0] = "2021-01-01T07:29:36.053Z"
    fields[15] = "290.18"
    fields[16] = "288.87"
    fields[17] = "296.31"
    fields[18] = "291.48"
    fields[19] = "283.78"
    fields[20] = "282.34"

    row = " ".join(fields)

    telemetry = parse_rad_row(row, "TB Sensor 1A")

    assert telemetry.metric == "TB Sensor 1A"
    assert telemetry.value == 290.18
    assert telemetry.unit == "K"
    assert telemetry.timestamp.tzinfo is not None
def test_parse_rad_row_rejects_wrong_field_count():
    row = " ".join(["0"] * 38)

    try:
        parse_rad_row(row, "TB Sensor 1A")
    except ValueError as exc:
        assert str(exc) == "Expected 39 fields, got 38"
    else:
        raise AssertionError("Malformed row was unexpectedly accepted")
def test_parse_rad_row_rejects_invalid_temperature():
    fields = ["0"] * 39

    fields[0] = "2021-01-01T07:29:36.053Z"
    fields[15] = "not-a-number"

    row = " ".join(fields)

    try:
        parse_rad_row(row, "TB Sensor 1A")
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Invalid temperature was unexpectedly accepted"
        )
def test_parse_rad_data_creates_readings_for_all_temperature_fields():
    fields = ["0"] * 39

    fields[0] = "2021-01-01T07:29:36.053Z"
    fields[15] = "290.18"
    fields[16] = "288.87"
    fields[17] = "296.31"
    fields[18] = "291.48"
    fields[19] = "283.78"
    fields[20] = "282.34"

    row_1 = " ".join(fields)

    fields[0] = "2021-01-01T07:30:36.053Z"

    row_2 = " ".join(fields)

    data = f"{row_1}\n{row_2}"

    from app.ingestion.telemetry_processor import parse_rad_data

    readings = parse_rad_data(data)

    assert len(readings) == 12
def test_parse_rad_data_skips_blank_lines():
    fields = ["0"] * 39

    fields[0] = "2021-01-01T07:29:36.053Z"
    fields[15] = "290.18"

    row = " ".join(fields)

    data = f"{row}\n\n   \n{row}"

    from app.ingestion.telemetry_processor import parse_rad_data

    readings = parse_rad_data(data)

    assert len(readings) == 12