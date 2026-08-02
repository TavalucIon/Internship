from rest_framework import viewsets # type: ignore
from rest_framework.generics import GenericAPIView, get_object_or_404 # type: ignore
from rest_framework.permissions import IsAuthenticated # type: ignore
from rest_framework.request import Request # type: ignore # 
from rest_framework.response import Response # type: ignore

from apps.blog.models import Blog, Category, Comment
from apps.blog.serializers import (
    BlogDetailSerializer,
    BlogSerializer,
    CategorySerializer,
    CommentCreateSerializer,
    CommentSerializer,
)
from apps.common.permissions import ReadOnly


class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    queryset = Category.objects.all()


class BlogListView(GenericAPIView):
    serializer_class = BlogSerializer
    permission_classes = (ReadOnly,)

    def get(self, request: Request) -> Response:
        blogs = Blog.objects.all()
        return Response(self.get_serializer(blogs, many=True).data)

class BlogCreateView(GenericAPIView):
    serializer_class = BlogSerializer
    permission_classes = (IsAuthenticated,)

    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        blog = serializer.save()
        return Response(self.serializer_class(blog).data)


class BlogItemView(GenericAPIView):
    serializer_class = BlogDetailSerializer
    permission_classes = (ReadOnly, IsAuthenticated)

    def get(self, request: Request, pk: int) -> Response:
        blog: Blog = get_object_or_404(Blog.objects.all(), pk=pk)
        return Response(self.get_serializer(blog).data)


class CommentCreateView(GenericAPIView):
    serializer_class = CommentCreateSerializer
    permission_classes = (IsAuthenticated,)

    def post(self, request: Request) -> Response:
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        comment = serializer.save()
        return Response(self.get_serializer(comment).data, status=201)
