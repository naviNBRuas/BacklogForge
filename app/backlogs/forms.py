from flask_wtf import FlaskForm
from wtforms import DateField, StringField, TextAreaField
from wtforms.validators import DataRequired, Length, Optional


class ProductBacklogForm(FlaskForm):
    notes = TextAreaField("Notas")


class SprintBacklogForm(FlaskForm):
    name = StringField("Nome", validators=[DataRequired(), Length(max=200)])
    start_date = DateField("Data de início", validators=[Optional()])
    end_date = DateField("Data de término", validators=[Optional()])
