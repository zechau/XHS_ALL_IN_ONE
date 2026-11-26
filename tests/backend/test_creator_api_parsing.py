from apis.xhs_creator_apis import XHS_Creator_Apis


class _FakeResponse:
    def __init__(self, payload):
        self._payload = payload

    def json(self):
        return self._payload


class _FakeHttp:
    def __init__(self, payload):
        self._payload = payload

    def post(self, *args, **kwargs):
        return _FakeResponse(self._payload)

    def get(self, *args, **kwargs):
        return _FakeResponse(self._payload)


def _make_api(payload):
    api = object.__new__(XHS_Creator_Apis)
    api.edith_url = "https://edith.example.test"
    api.http = _FakeHttp(payload)
    api._request_params = lambda *args, **kwargs: ({}, {}, "")
    api._proxies = lambda proxies=None: None
    return api


def test_get_topic_accepts_success_response_without_msg():
    api = _make_api({"success": True, "data": {"topic_info_dtos": [{"id": "topic-1"}]}})

    success, msg, payload = api.get_topic("治愈系面包")

    assert success is True
    assert msg == "成功"
    assert payload["data"]["topic_info_dtos"][0]["id"] == "topic-1"


def test_get_topic_reports_readable_error_without_msg():
    api = _make_api({"success": False, "code": 300012})

    success, msg, payload = api.get_topic("治愈系面包")

    assert success is False
    assert "话题搜索失败" in msg
    assert "300012" in msg
    assert payload == {"success": False, "code": 300012}


def test_get_location_info_accepts_success_response_without_msg():
    api = _make_api({"success": True, "data": {"poi_list": [{"poi_id": "poi-1"}]}})

    success, msg, payload = api.get_location_info("上海")

    assert success is True
    assert msg == "成功"
    assert payload["data"]["poi_list"][0]["poi_id"] == "poi-1"
