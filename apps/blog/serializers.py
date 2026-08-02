from rest_framework import serializers # type: ignore

from apps.blog.models import Blog, Category, Comment


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = "__all__"


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ("id", "blog", "text", "posted")


class CommentCreateSerializer(serializers.ModelSerializer):
    blog_id = serializers.PrimaryKeyRelatedField(
        queryset=Blog.objects.all(),
        source="blog",
        write_only=True,
    )
    blog = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Comment
        fields = ("id", "blog", "blog_id", "text", "posted")
        read_only_fields = ("id", "blog", "posted")


class BlogDetailSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Blog
        fields = "__all__"