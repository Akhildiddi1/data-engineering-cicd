from lambdas.ingestion.handler import handler


def test_handler():
    response = handler({}, {})
    assert response["statusCode"] == 200
