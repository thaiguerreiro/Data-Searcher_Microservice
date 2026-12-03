from flask import Flask, request, jsonify
import logging


logging.getLogger('werkzeug').setLevel(logging.ERROR)
app = Flask(__name__)


# Search items for exact matches
@app.route('/search/exact', methods=['POST'])
def searchExact():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({'error': 'Invalid request body'}), 400

    items = data.get('items')
    trait = data.get('trait')
    search = data.get('search')

    # Validate input
    if not isinstance(items, list) or not all(
        isinstance(item, dict) and isinstance(item.get('value'), dict)
        for item in items
    ):
        return jsonify({'success': False, 'error': 'Items must be a list of dictionaries with value dictionaries'}), 400

    if not isinstance(trait, str) or not trait:
        return jsonify({'success': False, 'error': 'Invalid trait parameter'}), 400

    if not isinstance(search, str):
        return jsonify({'success': False, 'error': 'Search must be a string'}), 400

    matchedItems = []

    for item in items:
        if trait in item['value'] and item['value'][trait].lower() == search.lower():
            matchedItems.append(item)

    return jsonify({'success': True, 'items': matchedItems}), 200


# Search items for inclusion matches
@app.route('/search/include', methods=['POST'])
def searchInclude():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({'success': False, 'error': 'Invalid request body'}), 400

    items = data.get('items')
    trait = data.get('trait')
    search = data.get('search')

    # Validate input
    if not isinstance(items, list) or not all(
        isinstance(item, dict) and isinstance(item.get('value'), dict)
        for item in items
    ):
        return jsonify({'success': False, 'error': 'Items must be a list of dictionaries with value dictionaries'}), 400

    if not isinstance(trait, str) or not trait:
        return jsonify({'success': False, 'error': 'Invalid trait parameter'}), 400

    if not isinstance(search, str):
        return jsonify({'success': False, 'error': 'Search must be a string'}), 400

    matchedItems = []

    for item in items:
        if trait in item['value'] and search.lower() in str(item['value'][trait]).lower():
            matchedItems.append(item)

    return jsonify({'success': True, 'data': matchedItems}), 200


if __name__ == '__main__':
    app.run(port=5189)