from flask import Flask, request
from flask_restful import Resource, Api

app = Flask(__name__)
api = Api(app)

contacts = []
contact_id_counter = 1

class ContactList(Resource):
    def get(self):
        return contacts

    def post(self):
        global contact_id_counter
        data = request.get_json()
        if "name" not in data or "phone" not in data or len(data["phone"]) != 10:
            return {"error": "Invalid contact"}, 400
        contact = {"id": contact_id_counter, "name": data["name"], "phone": data["phone"], "email": data.get("email", "")}
        contacts.append(contact)
        contact_id_counter += 1
        return contact, 201

class Contact(Resource):
    def put(self, id):
        data = request.get_json()
        for contact in contacts:
            if contact["id"] == id:
                if "phone" in data and len(data["phone"]) != 10:
                    return {"error": "Phone must be 10 digits"}, 400
                contact.update(data)
                return contact
        return {"error": "Contact not found"}, 404

    def delete(self, id):
        global contacts
        contacts = [c for c in contacts if c["id"] != id]
        return {"message": "Contact deleted"}

api.add_resource(ContactList, "/contacts")
api.add_resource(Contact, "/contacts/<int:id>")

if __name__ == "__main__":
    app.run()