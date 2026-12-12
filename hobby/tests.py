from django.test import TestCase

# Create your tests here.

import json

from .models import Task


class TaskApiTests(TestCase):
    def post_json(self, url, data):
        return self.client.post(url, json.dumps(data), content_type='application/json')

    def test_create_and_list(self):
        r = self.post_json('/api/tasks/', {'title': '  Kupic mleko '})
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.json()['title'], 'Kupic mleko')
        r = self.client.get('/api/tasks/')
        self.assertEqual(len(r.json()), 1)

    def test_empty_title_rejected(self):
        self.assertEqual(self.post_json('/api/tasks/', {'title': '   '}).status_code, 400)
        self.assertEqual(self.post_json('/api/tasks/', {}).status_code, 400)

    def test_invalid_json(self):
        r = self.client.post('/api/tasks/', 'nie json', content_type='application/json')
        self.assertEqual(r.status_code, 400)

    def test_patch_and_delete(self):
        task = Task.objects.create(title='x')
        r = self.client.patch(f'/api/tasks/{task.id}/', json.dumps({'completed': True}),
                              content_type='application/json')
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.json()['completed'])
        r = self.client.patch(f'/api/tasks/{task.id}/', json.dumps({'completed': 'tak'}),
                              content_type='application/json')
        self.assertEqual(r.status_code, 400)
        self.assertEqual(self.client.delete(f'/api/tasks/{task.id}/').status_code, 200)
        self.assertEqual(Task.objects.count(), 0)

    def test_missing_id(self):
        self.assertEqual(self.client.delete('/api/tasks/999/').status_code, 404)
        r = self.client.patch('/api/tasks/999/', json.dumps({'completed': True}),
                              content_type='application/json')
        self.assertEqual(r.status_code, 404)

    def test_csrf_enforced(self):
        from django.test import Client
        c = Client(enforce_csrf_checks=True)
        r = c.post('/api/tasks/', json.dumps({'title': 'a'}), content_type='application/json')
        self.assertEqual(r.status_code, 403)

    def test_page_sets_csrf_cookie(self):
        r = self.client.get('/taskboard/')
        self.assertEqual(r.status_code, 200)
        self.assertIn('csrftoken', r.cookies)


from .models import Game


class GamesApiTests(TestCase):
    def setUp(self):
        Game.objects.create(title='A', genre='RPG', platform='PC', release_year=2015,
                            description='x', completed=True)
        Game.objects.create(title='B', genre='FPS', platform='PC', release_year=2019,
                            description='y', completed=False)

    def test_returns_all_games_from_db(self):
        r = self.client.get('/api/games/')
        self.assertEqual(r.status_code, 200)
        data = r.json()
        self.assertEqual(data['count'], 2)
        self.assertEqual(len(data['items']), 2)
        item = data['items'][0]
        for key in ('id', 'title', 'genre', 'platform', 'release_year', 'completed'):
            self.assertIn(key, item)
        self.assertIsInstance(item['completed'], bool)
        self.assertIsInstance(item['release_year'], int)

    def test_filter_completed(self):
        done = self.client.get('/api/games/?completed=true').json()
        self.assertEqual([g['title'] for g in done['items']], ['A'])
        todo = self.client.get('/api/games/?completed=false').json()
        self.assertEqual([g['title'] for g in todo['items']], ['B'])

    def test_invalid_filter_value(self):
        r = self.client.get('/api/games/?completed=maybe')
        self.assertEqual(r.status_code, 400)
        self.assertIn('error', r.json())

    def test_empty_database(self):
        Game.objects.all().delete()
        r = self.client.get('/api/games/')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json(), {'count': 0, 'items': []})

    def test_gallery_page_has_api_section(self):
        r = self.client.get('/gallery/')
        self.assertContains(r, 'id="api-load-btn"')
        self.assertContains(r, 'games_api.js')
