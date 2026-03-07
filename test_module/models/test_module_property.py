from odoo import models, fields

class TestModuleModel(models.Model):
    _name = "module.property"
    _description = "Testing odoo model system"

    # Simple fields testing
    t_bool      = fields.Boolean(default=True)
    t_char      = fields.Char(required=True, default="Test")
    t_string    = fields.Text(string="t_STRING")
    t_arr       = fields.Selection(
        [
            ('arr_1','Arr_1'),
            ('arr_2','Arr_2'),
            ('arr_3','Arr_3'),
            ('arr_4','Arr_4')
        ], 
        help="Selection is used to test array of string",
        required=True,
        copy=False,
        default='arr_3',
    )
    t_float     = fields.Float()
    t_int       = fields.Integer(required=True)

    def _default_date(self):
        return fields.Date.today()

    def _default_datetime(self):
        return fields.Datetime.add(fields.Datetime.now(),months=5)

    t_date      = fields.Date(default=_default_date)
    t_datetime  = fields.Datetime(default=_default_datetime)
    t_binary    = fields.Binary()
    t_html      = fields.Html()

    # Relation fields testing
    


