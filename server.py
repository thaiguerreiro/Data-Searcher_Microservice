from flask import Flask, request, jsonify
import logging


logging.getLogger('werkzeug').setLevel(logging.ERROR)
app = Flask(__name__)


# Search items for exact matches
@app.route('/search/exact', methods=['POST'])
def searchExact():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({'success': False, 'error': 'Invalid request body'}), 400

    items = data.get('items')
    trait = data.get('trait')
    search = data.get('search')

    if not isinstance(items, dict):
        return jsonify({'success': False, 'error': 'Invalid items format'}), 400

    if not isinstance(trait, str) or not trait:
        return jsonify({'success': False, 'error': 'Invalid trait parameter'}), 400

    if not isinstance(search, str):
        return jsonify({'success': False, 'error': 'Invalid search parameter'}), 400

    matchedItems = {}

    for key, value in items.items():
        # Search by key
        if trait == "key":
            if key.lower() == search.lower():
                matchedItems[key] = value

        # Search by trait
        elif trait in value and str(value[trait]).lower() == search.lower():
            matchedItems[key] = value

    return jsonify({'success': True, 'data': matchedItems}), 200


# Search items for inclusion matches
@app.route('/search/include', methods=['POST'])
def searchInclude():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({'success': False, 'error': 'Invalid request body'}), 400

    items = data.get('items')
    trait = data.get('trait')
    search = data.get('search')

    if not isinstance(items, dict):
        return jsonify({'success': False, 'error': 'Invalid items format'}), 400

    if not isinstance(trait, str) or not trait:
        return jsonify({'success': False, 'error': 'Invalid trait parameter'}), 400

    if not isinstance(search, str):
        return jsonify({'success': False, 'error': 'Invalid search parameter'}), 400

    matchedItems = {}

    for key, value in items.items():
        # Search by key
        if trait == "key":
            if search.lower() in key.lower():
                matchedItems[key] = value

        elif trait in value and search.lower() in str(value[trait]).lower():
            matchedItems[key] = value

    return jsonify({'success': True, 'data': matchedItems}), 200


if __name__ == '__main__':
    app.run(port=5189)