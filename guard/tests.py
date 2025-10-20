from django.test import TestCase
from django.urls import reverse

# Create your tests here.
class PredictViewTestCase(TestCase):  
  def test_predict_view_post_not_sql(self):
    # Prepare test data
    post_data = {'user_input': "print('Hello, world!')"}
    
    # Make POST request to the view
    response = self.client.post(reverse('predict'), post_data)
    
    # Check response status code
    self.assertEqual(response.status_code, 200)
    
    # Check if warning is shown
    self.assertContains(response, 'Not a proper code for the prompt,please try again')
