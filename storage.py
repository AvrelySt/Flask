from models import Ad


_ads = {}
_next_id = 1

def create_ad(ad_data):
    global _next_id
    ad = Ad.from_dict(ad_data)
    ad.id = _next_id
    _ads[_next_id] = ad
    _next_id += 1
    return ad

def get_ad(ad_id):
    return _ads.get(ad_id)

def update_ad(ad_id, new_data):
    ad = _ads.get(ad_id)
    if not ad:
        return None

    if 'title' in new_data:
        ad.title = new_data['title']
    if 'description' in new_data:
        ad.description = new_data['description']
    if 'owner' in new_data:
        ad.owner = new_data['owner']

    return ad

def delete_ad(ad_id):
    return _ads.pop(ad_id, None)

def list_ads():
    return list(_ads.values())