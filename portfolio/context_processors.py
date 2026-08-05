from portfolio_app.models import SocialLink, Resume

def global_data(request):

    return {

        "socials":SocialLink.objects.all(),

        "resume":Resume.objects.first()

    }