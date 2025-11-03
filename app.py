from flask import Flask, render_template, request, jsonify, send_file
import os
from docx import Document
from io import BytesIO
import re

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def extract_placeholders(text):
    """Extract placeholders from text using various patterns"""
    # Common patterns: {{variable}}, {variable}, [variable], <variable>
    # Priority order: match most specific patterns first
    patterns = [
        r'\{\{([^}]+)\}\}',  # {{variable}} - match this first
        r'\[([^\]]+)\]',     # [variable]
        r'<([^>]+)>',        # <variable>
    ]
    
    placeholders = []
    seen_positions = set()
    
    for pattern in patterns:
        matches = re.finditer(pattern, text)
        for match in matches:
            # Only add if this position hasn't been matched by a higher priority pattern
            start, end = match.span()
            if not any(start >= s and end <= e for s, e in seen_positions):
                placeholder = match.group(1).strip()
                if placeholder and placeholder not in placeholders:
                    placeholders.append(placeholder)
                    seen_positions.add((start, end))
    
    return placeholders

def extract_document_structure(doc_path):
    """Extract document structure with placeholders"""
    doc = Document(doc_path)
    content = []
    all_placeholders = []
    
    for paragraph in doc.paragraphs:
        text = paragraph.text
        if text.strip():
            placeholders = extract_placeholders(text)
            all_placeholders.extend(placeholders)
            content.append({
                'text': text,
                'placeholders': placeholders
            })
    
    # Also check tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    text = paragraph.text
                    if text.strip():
                        placeholders = extract_placeholders(text)
                        all_placeholders.extend(placeholders)
                        content.append({
                            'text': text,
                            'placeholders': placeholders
                        })
    
    # Get unique placeholders while preserving order
    seen = set()
    unique_placeholders = []
    for placeholder in all_placeholders:
        if placeholder not in seen:
            seen.add(placeholder)
            unique_placeholders.append(placeholder)
    
    return {
        'content': content,
        'placeholders': unique_placeholders
    }

def fill_document(template_path, values):
    """Fill document with provided values"""
    doc = Document(template_path)
    
    # Replace placeholders in paragraphs
    for paragraph in doc.paragraphs:
        for run in paragraph.runs:
            text = run.text
            for placeholder, value in values.items():
                # Try different patterns
                text = text.replace(f'{{{{{placeholder}}}}}', value)
                text = text.replace(f'{{{placeholder}}}', value)
                text = text.replace(f'[{placeholder}]', value)
                text = text.replace(f'<{placeholder}>', value)
            run.text = text
    
    # Replace placeholders in tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        text = run.text
                        for placeholder, value in values.items():
                            text = text.replace(f'{{{{{placeholder}}}}}', value)
                            text = text.replace(f'{{{placeholder}}}', value)
                            text = text.replace(f'[{placeholder}]', value)
                            text = text.replace(f'<{placeholder}>', value)
                        run.text = text
    
    return doc

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_document():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not file.filename.endswith('.docx'):
        return jsonify({'error': 'Only .docx files are supported'}), 400
    
    # Save uploaded file
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)
    
    # Extract structure
    try:
        structure = extract_document_structure(filepath)
        print(f"Successfully processed: {file.filename}")
        print(f"Found placeholders: {structure['placeholders']}")
        return jsonify({
            'success': True,
            'filename': file.filename,
            'structure': structure,
            'filepath': filepath
        })
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/generate', methods=['POST'])
def generate_document():
    data = request.json
    filepath = data.get('filepath')
    values = data.get('values', {})
    
    print(f"Generate request received")
    print(f"Filepath: {filepath}")
    print(f"Values received: {len(values)} placeholders")
    
    if not filepath or not os.path.exists(filepath):
        print(f"ERROR: Template file not found: {filepath}")
        return jsonify({'error': 'Template file not found'}), 404
    
    try:
        # Fill the document
        print("Filling document...")
        filled_doc = fill_document(filepath, values)
        
        # Create in-memory file
        print("Creating output file...")
        output = BytesIO()
        filled_doc.save(output)
        output.seek(0)
        
        print("Document generated successfully!")
        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            as_attachment=True,
            download_name='completed_document.docx'
        )
    except Exception as e:
        print(f"ERROR generating document: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

