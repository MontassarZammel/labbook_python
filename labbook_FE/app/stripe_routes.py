import os
import stripe
from flask import Blueprint, jsonify, request

stripe_routes = Blueprint('stripe_routes', __name__)

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

@stripe_routes.route('/create-checkout-session', methods=['POST'])
def create_checkout_session():
    try:
       
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            mode='subscription',
            line_items=[{
                'price': os.getenv("PRICE_ID"), 
                'quantity': 1,
            }],
            success_url='http://localhost:5000/success',
            cancel_url='http://localhost:5000/cancel',
        )

        return jsonify({'url': checkout_session.url})
    except Exception as e:
        return jsonify(error=str(e)), 400
