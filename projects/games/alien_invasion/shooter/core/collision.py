def aabb(a, b, shrink=4):
    return (a.x + shrink < b.x + b.w - shrink and
            a.x + a.w - shrink > b.x + shrink and
            a.y + shrink < b.y + b.h - shrink and
            a.y + a.h - shrink > b.y + shrink)
