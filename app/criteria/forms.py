from flask_wtf import FlaskForm
from wtforms import TextAreaField
from wtforms.validators import DataRequired


class AcceptanceCriterionForm(FlaskForm):
    given_text = TextAreaField("Dado", validators=[DataRequired()])
    when_text = TextAreaField("Quando", validators=[DataRequired()])
    then_text = TextAreaField("Então", validators=[DataRequired()])
