from flask import Flask, request, jsonify
app = Flask(__name__)
usuarios = {}
id = 1

@app.route('/user', methods=['POST'])
def create_user():
    global id
    data = request.get_json()
    usuario = {
        'id': id,
        'nome': data.get('nome'),
        'idade': data.get('idade'), 
        'sexo': data.get('sexo'),
        'email': data.get('email')
    }
    usuarios[id] = usuario
    id += 1
   
    return jsonify(usuario), 201

@app.route('/user/<int:id>', methods=['GET'])
def get_user(id):
    if id in usuarios:
        return jsonify(usuarios[id])
    else:
   
        return jsonify({'mensagem': 'Usuário não encontrado'}), 404
    
@app.route('/user/<int:id>', methods=['PUT'])
def update_user(id):
    if id in usuarios:
        data = request.get_json() 
        usuario = {
            'id': id,
            'nome': data.get('nome'),
            'idade': data.get('idade'), 
            'sexo': data.get('sexo'),
            'email': data.get('email')
        }
        usuarios[id] = usuario
        return jsonify(usuario)
    else:
        return jsonify({'mensagem': 'Usuário não encontrado'}), 404
    
@app.route('/user/<int:id>', methods=['DELETE'])
def delete_user(id):
    if id in usuarios:
        del usuarios[id]
        return jsonify({'mensagem': 'Usuário deletado'})
    else:
        return jsonify({'mensagem': 'Usuário não encontrado'}), 404

if __name__ == '__main__':
    app.run(debug=True)
 