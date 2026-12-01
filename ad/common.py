import os, re
F="/home/claude/ad/f/node_modules/@fontsource/"
def setup(pg):
    pg.route("**/*supabase*",lambda r:r.abort())
    pg.route("**/fonts.googleapis.com/**",lambda r:r.fulfill(status=200,content_type="text/css",body=open("/home/claude/ad/fonts.css").read()))
    def font(r):
        p=F+r.request.url.split("/__f/")[1]
        r.fulfill(status=200,content_type="font/woff2",body=open(p,"rb").read(),headers={"Access-Control-Allow-Origin":"*"})
    pg.route("**/__f/**",font)
