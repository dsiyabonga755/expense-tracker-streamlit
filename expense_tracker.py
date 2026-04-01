import streamlit as st
import pandas as pd

st.set_page_config(page_title='Expense Tracker', page_icon='■')

st.title('■ My Daily Expense Tracker')
st.write('Track where your money goes — one expense at a time.')

# session_state = app's memory
# expenses = list of money entries
if 'expenses' not in st.session_state:  # if expenses list not in memory(session_state) 
    st.session_state.expenses = []        # create an empty list into the app memory

st.subheader('Add a New Expense')

col1, col2 = st.columns(2)

with col1:
  category = st.selectbox(
  'Category',
 ['Food', 'Transport', 'Airtime', 'Rent', 'Shopping', 'Entertainment', 'Other']
)

with col2:
  amount = st.number_input(
 'Amount (R)',
 min_value=0.01,
 step=0.50
)

note = st.text_input('Note (optional)', placeholder='e.g. Lunch at work')

if st.button('Add Expense', type='primary'):
  st.session_state.expenses.append({


'Category': category,
'Amount': amount,
'Note': note
})
st.success(f'Added ${amount:.2f} for {category}!')

if st.session_state.expenses:
  df = pd.DataFrame(st.session_state.expenses)

st.subheader('Your Spending Summary')
total = df['Amount'].sum()
st.metric('Total Spent Today', f'${total:.2f}')

st.subheader('Spending by Category')
chart_data = df.groupby('Category')['Amount'].sum()
st.bar_chart(chart_data)

st.subheader('All Expenses')
st.dataframe(df, use_container_width=True, hide_index=True)

if st.button('Clear All Expenses'):
   st.session_state.expenses = []
   st.rerun()

else:
   st.info('No expenses yet. Add your first one above!')
