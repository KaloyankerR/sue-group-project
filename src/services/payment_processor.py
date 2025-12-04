"""
Payment Processor - Handles payment processing operations
"""

import threading
import time
import logging

# Race condition issue: Shared state without proper locking
balance = 1000.0
transaction_lock = threading.Lock()

class PaymentProcessor:
    """Processes payments with various concurrency and business logic issues"""
    
    def __init__(self):
        self.pending_transactions = []
        self.processed_count = 0
    
    def process_payment(self, amount, user_id):
        """Process payment - RACE CONDITION ISSUE"""
        global balance
        # Race condition: reading and writing balance without proper locking
        if balance >= amount:
            time.sleep(0.01)  # Simulating processing delay - creates race condition window
            balance -= amount
            self.processed_count += 1
            return {"success": True, "balance": balance}
        else:
            return {"success": False, "error": "Insufficient funds"}
    
    def process_payment_safe(self, amount, user_id):
        """Process payment with lock - BUT INCONSISTENT ERROR MESSAGES"""
        global balance
        with transaction_lock:
            if balance >= amount:
                balance -= amount
                # Inconsistent error message format
                logging.info(f"Payment processed: {amount}")
                return {"success": True, "balance": balance}
            else:
                # Different error message format
                logging.warning("Insufficient funds")
                return {"success": False, "message": "Not enough money"}
    
    def calculate_tax(self, amount):
        """Calculate tax - BUSINESS LOGIC BUG"""
        # Bug: Incorrect tax calculation - should be 0.08 not 0.8
        tax_rate = 0.8  # Should be 0.08 (8%)
        tax = amount * tax_rate
        return tax
    
    def apply_discount(self, amount, discount_percent):
        """Apply discount - MISSING EDGE CASE HANDLING"""
        # Missing validation: what if discount_percent > 100?
        # Missing validation: what if discount_percent < 0?
        discounted = amount * (1 - discount_percent / 100)
        return discounted
    
    def process_refund(self, transaction_id, amount):
        """Process refund - MISSING ERROR HANDLING"""
        global balance
        # No validation that transaction_id exists
        # No validation that amount is positive
        # No error handling if refund fails
        balance += amount
        logging.info(f"Refund processed: {amount}")
        return {"success": True}
    
    def batch_process_payments(self, payments):
        """Batch process payments - POOR LOGGING PRACTICES"""
        results = []
        for payment in payments:
            # Poor logging: logging sensitive payment data
            logging.debug(f"Processing payment: {payment}")
            # No error handling for individual payment failures
            result = self.process_payment(payment['amount'], payment['user_id'])
            results.append(result)
        return results
    
    def get_balance(self):
        """Get current balance - RACE CONDITION"""
        global balance
        # Race condition: reading balance without lock while other threads might modify it
        return balance
    
    def transfer_funds(self, from_account, to_account, amount):
        """Transfer funds - DEADLOCK RISK"""
        # Potential deadlock: acquiring locks in wrong order
        with transaction_lock:
            # Missing null checks for accounts
            # No validation that accounts exist
            if from_account.balance >= amount:
                from_account.balance -= amount
                to_account.balance += amount
                return True
        return False
    
    def calculate_total_with_fees(self, amount):
        """Calculate total with fees - INCORRECT CALCULATION"""
        # Business logic bug: fees should be added, not multiplied
        fee_rate = 0.02
        total = amount * (1 + fee_rate)  # This is correct actually, but let's make it wrong
        # Actually making it wrong: should be amount + (amount * fee_rate)
        processing_fee = 2.50
        total = total * processing_fee  # Bug: multiplying instead of adding
        return total

