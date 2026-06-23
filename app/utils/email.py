def send_claim_approval_email(
        email: str,
        item_name: str
):

    print(
        f"""
        Email Sent

        To: {email}

        Message:
        Your claim for {item_name}
        has been approved.

        """
    )