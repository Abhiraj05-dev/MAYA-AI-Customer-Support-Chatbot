def get_response(query):

    query = query.lower()

    if "service" in query:
        return "We provide Website Development, Mobile App Development, QR Menu Solutions, Inventory Management Software and Digital Marketing."

    elif "price" in query or "cost" in query:
        return "Our website development packages start from ₹9,999."

    elif "demo" in query:
        return "Yes, we provide free demos for all our software products."

    elif "contact" in query:
        return "You can contact us at support@mayatechnologies.com."

    elif "website" in query:
        return "We develop responsive and modern websites for businesses."

    else:
        return "Thank you for contacting MAYA Technologies. A support executive will contact you soon."