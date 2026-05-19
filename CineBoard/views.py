from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse
from django.views import generic
from django.urls import reverse
from . import models
from . import forms

class MovieListView(generic.ListView):
    model = models.Movie
    template_name = 'cb/movies_list.html'
    form_class = forms.MovieForm
    context_object_name = 'movies'

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return self.model.objects.filter(title__icontains=query)
        return self.model.objects.all()


class MovieDetailView(generic.DetailView):
    model = models.Movie
    template_name = 'cb/movie_detail.html'
    context_object_name = 'movie'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comments'] = self.object.comments.all()
        context['form'] = forms.CommentForm()
        return context
    

class MovieCreateView(generic.CreateView):
    model = models.Movie
    template_name = 'cb/movie_form.html'
    form_class = forms.MovieForm
    success_url = '/movies/'

    def form_valid(self, form):
        print(form.cleaned_data)
        return super(MovieCreateView, self).form_valid(form=form)
    

class MovieUpdateView(generic.UpdateView):
    model = models.Movie
    template_name = 'cb/movie_form.html'
    form_class = forms.MovieForm
    success_url = '/movies/'

    def form_valid(self, form):
        print(form.cleaned_data)
        return super(MovieUpdateView, self).form_valid(form=form)
    
    def get_object(self, **kwargs):
        pk = self.kwargs.get('pk')
        return get_object_or_404(models.Movie, pk=pk)

    def get_success_url(self):
        return reverse('movie_detail', kwargs={'pk': self.object.pk})
    
    
class MovieDeleteView(generic.DeleteView):
    model = models.Movie
    template_name = 'cb/movie_confirm_delete.html'
    success_url = '/movies/'

    def get_object(self, **kwargs):
        pk = self.kwargs.get('pk')
        return get_object_or_404(models.Movie, pk=pk)
    
    
class GenreListView(generic.ListView):
    model = models.Movie
    template_name = 'cb/genres_list.html'
    context_object_name = 'movies'
    
    def get_queryset(self):
        genre_id = self.kwargs['pk']
        return models.Movie.objects.filter(genres__id=genre_id)
    
    
class CommentCreateView(LoginRequiredMixin, generic.CreateView):
    model = models.Comment
    template_name = 'cb/comment_form.html'
    form_class = forms.CommentForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.movie_id = self.kwargs['pk']
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('movie_detail', kwargs={'pk': self.kwargs['pk']})
    
    
class VIPSeatsCreateView(LoginRequiredMixin, generic.CreateView):
    model = models.ViPSeats
    template_name = 'cb/vip_form.html'
    fields = ['seat_number']

    def form_valid(self, form):

        if models.ViPSeats.objects.filter(user=self.request.user).exists():
            return HttpResponse('У вас уже есть VIP место')

        form.instance.user = self.request.user
        form.instance.movie_id = self.kwargs['pk']

        return super().form_valid(form)

    def get_success_url(self):
        return reverse('movie_detail', kwargs={'pk': self.kwargs['pk']})

