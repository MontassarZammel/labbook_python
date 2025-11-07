import logging
from flask import request
from flask_restful import Resource

from app.models.Payment import Payment
from app.models.Logs import Logs
from app.models.General import compose_ret
from app.models.Constants import Constants


class PaymentStart(Resource):
    log = logging.getLogger('log_services')

    def post(self):
        try:
            args = request.get_json(silent=True) or {}
        except Exception:
            args = {}

        if 'email' not in args or not args['email']:
            self.log.error(Logs.fileline() + ' : Missing email in request')
            return compose_ret('', Constants.cst_content_type_json, 400)

        user_email = args['email']
        session = Payment.create_checkout_session(user_email)

        if not session:
            self.log.error(Logs.fileline() + ' : Failed to create checkout session')
            return compose_ret('', Constants.cst_content_type_json, 500)

        payload = {"checkout_url": session.url}
        self.log.info(Logs.fileline() + f" : Checkout session created for {user_email}")
        return compose_ret(payload, Constants.cst_content_type_json)


class PaymentStatus(Resource):
    log = logging.getLogger('log_services')

    def get(self, email):
        if not email:
            return compose_ret({'active': False}, Constants.cst_content_type_json)

        status = Payment.get_user_subscription_status(email)
        return compose_ret({'active': status}, Constants.cst_content_type_json)
