from flask_wtf import FlaskForm
from wtforms import StringField, DecimalField, IntegerField, TextAreaField
from wtforms.validators import DataRequired, Length, NumberRange, Optional

class ProductForm(FlaskForm):
    name = StringField("Название товара", validators=[
        DataRequired(message="Введите название"),
        Length(max=120)
    ])
    category = StringField("Категория", validators=[
        DataRequired(message="Введите категорию"),
        Length(max=80)
    ])
    price = DecimalField("Цена (Б)", validators=[
        DataRequired(message="Введите цену"),
        NumberRange(min=0.01, message="Цена должна быть больше 0")
    ])
    stock = IntegerField("Остаток на складе", validators=[
        Optional(),
        NumberRange(min=0, message="Остаток не может быть отрицательным")
    ], default=0)
    description = TextAreaField("Описание", validators=[Optional()])