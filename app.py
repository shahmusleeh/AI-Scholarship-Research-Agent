import tempfile
from pathlib import Path
import streamlit as st
from agent import ScholarScout, TASKS

st.set_page_config(page_title='ScholarScout', page_icon='🎓', layout='centered')
st.title('🎓 ScholarScout')
st.write('Scholarship research and planning assistant')
st.warning('Demonstration only: scholarship records are fictional. All amounts are in CNY.')
with st.sidebar:
    st.header('Agent tools')
    st.markdown('1. Scholarship search\n2. Budget calculator\n3. Deadline checker\n4. Report writer')
    st.caption('Rule-based automatic tool selection. No API key required.')
example = st.selectbox('Choose an example or enter your own question', ['Custom question'] + TASKS)
query = st.text_area('Your request', value='' if example == 'Custom question' else example, key='query_'+example, height=110)
if st.button('Run agent', type='primary'):
    if not query.strip():
        st.warning('Enter a question first.')
    else:
        with tempfile.TemporaryDirectory() as directory:
            agent = ScholarScout(output_dir=directory)
            response = agent.run(query.strip())
            path = Path(directory) / 'scholarship_report.txt'
            report = path.read_text(encoding='utf-8') if path.exists() else None
            if report is not None:
                response = response.replace(str(path), 'scholarship_report.txt')
            st.session_state['result'] = (response, [t['tool'] for t in agent.trace], report)
if 'result' in st.session_state:
    response, tools, report = st.session_state['result']
    st.subheader('Agent response')
    st.text(response)
    st.subheader('Tools selected')
    st.write(' → '.join(tools) if tools else 'No tools called')
    st.metric('Tool calls', len(tools))
    if report is not None:
        st.download_button('Download scholarship report', report, file_name='scholarship_report.txt', mime='text/plain')
