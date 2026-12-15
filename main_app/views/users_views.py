from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView
from django.contrib.auth import logout
from django.shortcuts import redirect

from django.contrib.auth import get_user_model
from ..forms import SignUpForm, UserUpdateForm

# read one
class UserDetails(LoginRequiredMixin, DetailView):
    model = get_user_model()
    template_name = 'users/user_details.html'
    pk_url_kwarg = 'user_id'
    context_object_name = 'user'

    def get_queryset(self):
        return super().get_queryset().filter(pk=self.request.user.pk)


# sign up
class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = 'registration/signup.html'
    success_url = '/auth/login'

    def form_valid(self, form):
        form.instance.accepted = True
        return super().form_valid(form)


# update
class UpdateUserView(LoginRequiredMixin, UpdateView):
    model = get_user_model()
    form_class = UserUpdateForm
    template_name = 'users/user_form.html'
    pk_url_kwarg = 'user_id'
    context_object_name = 'user'

    def get_queryset(self):
        return super().get_queryset().filter(pk=self.request.user.pk)

    def get_success_url(self):
        return f'/users/{self.object.pk}/'


# delete
class DeleteUserView(LoginRequiredMixin, DeleteView):
    model = get_user_model()
    pk_url_kwarg = 'user_id'
    success_url = '/'

    def get_queryset(self):
        return super().get_queryset().filter(pk=self.request.user.pk)

    def form_valid(self, form):
        user = self.request.user
        user.is_active = False
        user.save(update_fields=["is_active"])
        logout(self.request)
        return redirect(self.success_url)