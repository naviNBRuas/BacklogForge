import re

from tests.conftest import signup_and_login


def _selected(html, field):
    select = re.search(rf'<select[^>]*name="{field}"[^>]*>(.*?)</select>', html, re.S).group(1)
    match = re.search(r'<option selected value="([^"]*)"|<option value="([^"]*)" selected', select)
    return next(g for g in match.groups() if g is not None) if match else None


def test_estimate_form_preselects_integer_impact(client):
    """Impact is stored as a float (2.0); the select must still show "2" as selected,
    otherwise saving the form again silently clears the impact."""
    signup_and_login(client)
    resp = client.post("/projects/new", data={"name": "Proj", "description": ""})
    project_id = int(resp.headers["Location"].rstrip("/").split("/")[-1])
    resp = client.post(
        f"/projects/{project_id}/product/stories/new",
        data={"role_text": "customer", "action_text": "x", "benefit_text": "y"},
    )
    story_id = int(resp.headers["Location"].rstrip("/").split("/")[-1])
    client.post(
        f"/projects/{project_id}/stories/{story_id}/estimate",
        data={"story_points": "5", "moscow": "M", "epic_id": "0", "rice_reach": "100",
              "rice_impact": "2", "rice_confidence": "1.0", "rice_effort": "5"},
    )

    html = client.get(f"/projects/{project_id}/stories/{story_id}").data.decode()
    assert _selected(html, "rice_impact") == "2"
    assert _selected(html, "rice_confidence") == "1.0"
    assert _selected(html, "story_points") == "5"
