from datetime import datetime

class Ad:
    def __init__(self, title, description, owner, ad_id=None, created_at=None):
        self.id = ad_id or int(datetime.timestamp(datetime.now()) * 1000)  # простой генератор ID
        self.title = title
        self.description = description
        self.owner = owner
        self.created_at = created_at or datetime.utcnow().isoformat()

    def to_dict(self):

        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'owner': self.owner,
            'created_at': self.created_at
        }

    @staticmethod
    def from_dict(data):

        return Ad(
            title=data.get('title'),
            description=data.get('description'),
            owner=data.get('owner')
        )