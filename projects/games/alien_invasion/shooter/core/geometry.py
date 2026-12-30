import pygame


def letterbox(screen, logical_w, logical_h):
    sw, sh = screen.get_size()
    scale = min(sw / logical_w, sh / logical_h)
    w = int(logical_w * scale)
    h = int(logical_h * scale)
    x = (sw - w) // 2
    y = (sh - h) // 2
    return pygame.Rect(x, y, w, h), scale


def to_logical(pos, viewport, scale):
    x, y = pos
    return ((x - viewport.x) / scale, (y - viewport.y) / scale)
