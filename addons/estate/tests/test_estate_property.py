from odoo.exceptions import UserError, ValidationError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestEstateProperty(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.buyer = cls.env['res.partner'].create({'name': 'Test Buyer'})
        cls.prop = cls.env['estate.property'].create({
            'name': 'Test House',
            'expected_price': 500_000_000.0,
            'living_area': 80,
            'garden_area': 20,
        })

    def test_computed_fields(self):
        self.assertEqual(self.prop.total_area, 100)
        self.assertEqual(self.prop.price_per_sqm, 5_000_000.0)

        zero_area_prop = self.env['estate.property'].create({
            'name': 'Empty Plot',
            'expected_price': 100_000_000.0,
        })
        self.assertEqual(zero_area_prop.total_area, 0)
        self.assertEqual(zero_area_prop.price_per_sqm, 0.0)

    def test_offer_accept_and_min_price_validation(self):
        low_offer = self.env['estate.property.offer'].create({
            'price': 400_000_000.0,
            'partner_id': self.buyer.id,
            'property_id': self.prop.id,
        })
        with self.assertRaises(ValidationError), self.cr.savepoint():
            low_offer.action_accept()

        valid_offer = self.env['estate.property.offer'].create({
            'price': 460_000_000.0,
            'partner_id': self.buyer.id,
            'property_id': self.prop.id,
        })
        valid_offer.action_accept()
        self.assertEqual(self.prop.selling_price, 460_000_000.0)
        self.assertEqual(self.prop.buyer_id, self.buyer)
        self.assertEqual(self.prop.state, 'offer_accepted')

    def test_sold_property_cannot_be_canceled(self):
        offer = self.env['estate.property.offer'].create({
            'price': 480_000_000.0,
            'partner_id': self.buyer.id,
            'property_id': self.prop.id,
        })
        offer.action_accept()
        self.prop.action_sold()
        self.assertEqual(self.prop.state, 'sold')

        with self.assertRaises(UserError):
            self.prop.action_cancel()
