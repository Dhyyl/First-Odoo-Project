from odoo import fields, models
from odoo.exceptions import UserError


class EstatePropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Real Estate Property Offer'
    _order = 'price desc'

    price = fields.Float(string='Price', required=True)
    status = fields.Selection(
        selection=[
            ('accepted', 'Accepted'),
            ('refused', 'Refused'),
        ],
        string='Status',
        copy=False,
    )
    partner_id = fields.Many2one('res.partner', string='Buyer', required=True)
    property_id = fields.Many2one('estate.property', string='Property', required=True, ondelete='cascade')

    _sql_constraints = [
        ('check_offer_price', 'CHECK(price > 0)', 'Offer price must be strictly positive.'),
    ]

    def action_accept(self):
        for offer in self:
            if offer.property_id.state in ('sold', 'canceled'):
                raise UserError('Cannot accept an offer for a sold or canceled property.')
            if any(o.status == 'accepted' for o in offer.property_id.offer_ids if o != offer):
                raise UserError('Another offer has already been accepted for this property.')
            offer.status = 'accepted'
            offer.property_id.write({
                'buyer_id': offer.partner_id.id,
                'selling_price': offer.price,
                'state': 'offer_accepted',
            })
        return True

    def action_refuse(self):
        for offer in self:
            offer.status = 'refused'
        return True
