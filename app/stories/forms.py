from flask_wtf import FlaskForm
from wtforms import FloatField, SelectField, StringField
from wtforms.validators import DataRequired, InputRequired, Length, Optional

from app.models import MOSCOW_VALUES, RICE_CONFIDENCE_VALUES, RICE_IMPACT_VALUES, STORY_POINTS_VALUES

STORY_POINTS_CHOICES = [("", "—")] + [(str(v), str(v)) for v in STORY_POINTS_VALUES]
MOSCOW_CHOICES = [("", "—")] + [(v, v) for v in MOSCOW_VALUES]
IMPACT_CHOICES = [("", "—")] + [(str(v), str(v)) for v in RICE_IMPACT_VALUES]
CONFIDENCE_LABELS = {1.0: "100%", 0.8: "80%", 0.5: "50%"}
CONFIDENCE_CHOICES = [("", "—")] + [(str(v), CONFIDENCE_LABELS[v]) for v in RICE_CONFIDENCE_VALUES]


class UserStoryForm(FlaskForm):
    role_text = StringField("Como (papel)", validators=[DataRequired(), Length(max=200)])
    action_text = StringField("Eu quero", validators=[DataRequired(), Length(max=300)])
    benefit_text = StringField("Para", validators=[DataRequired(), Length(max=300)])


class StoryEstimateForm(FlaskForm):
    story_points = SelectField("Story points", choices=STORY_POINTS_CHOICES, validators=[Optional()])
    moscow = SelectField("MoSCoW", choices=MOSCOW_CHOICES, validators=[Optional()])
    epic_id = SelectField("Épico", coerce=int, validators=[Optional()])
    rice_reach = FloatField("Reach (alcance, nº de usuários)", validators=[Optional()])
    rice_impact = SelectField("Impact (impacto)", choices=IMPACT_CHOICES, validators=[Optional()])
    rice_confidence = SelectField("Confidence (confiança)", choices=CONFIDENCE_CHOICES, validators=[Optional()])
    rice_effort = SelectField("Effort (esforço)", choices=STORY_POINTS_CHOICES, validators=[Optional()])


class MoveStoryForm(FlaskForm):
    sprint_backlog_id = SelectField("Mover para", coerce=int, validators=[InputRequired()])
