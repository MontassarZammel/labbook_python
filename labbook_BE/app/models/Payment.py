
import logging
import mysql.connector
import stripe

from app.models.DB import DB
from app.models.Logs import Logs
from app.models.Constants import Constants

class Payment:
    log = logging.getLogger('log_db')

    stripe.api_key = "sk_test_51S2XjmAida8xihR8xwahf8ISZJrSd9AaKHlzAfJMSAv2MD8mZgJ3ZxUObQa4Gam8dHYpMfDFJkQrryTKlZB75Dej00PtLMNckW"  

    @staticmethod
    def create_checkout_session(user_email):
        try:
            session = stripe.checkout.Session.create(
                mode="subscription",
                payment_method_types=["card"],
                line_items=[{
                    "price_data": {
                        "currency": "usd",
                        "product_data": {"name": "LabBook Monthly Subscription"},
                        "unit_amount": 2000,  # $20
                        "recurring": {"interval": "month"},
                    },
                    "quantity": 1,
                }],
                customer_email=user_email,
                success_url="http://localhost:5000/sigl/success?session_id={CHECKOUT_SESSION_ID}",
                cancel_url="http://localhost:5000/sigl/cancel",
            )
            return session
        except Exception as e:
            Payment.log.error(Logs.fileline() + f" : Stripe error = {e}")
            return None
    
    @staticmethod
    def get_user_subscription_status(user_email):
        """
        Check if a user currently has an active subscription on Stripe.
        Returns True if active, False otherwise.
        """
        try:
            customers = stripe.Customer.list(email=user_email, limit=1)
            if not customers.data:
                return False

            customer_id = customers.data[0].id
            subscriptions = stripe.Subscription.list(customer=customer_id, limit=1)

            if subscriptions.data and subscriptions.data[0].status == "active":
                return True
            return False

        except Exception as e:
            Payment.log.error(Logs.fileline() + f" : Error checking subscription for {user_email} - {e}")
            return False
        
