#include <X11/Xcursor/Xcursor.h>
#include <hyprcursor/hyprcursor.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define check(b)                                                               \
  do {                                                                         \
    if (!(b)) {                                                                \
      fprintf(stderr, "Failed at %s %dpx line %d: %s\n", name, n, __LINE__,    \
              #b);                                                             \
      return 1;                                                                \
    }                                                                          \
  } while (0)
int main(int argc, char **argv) {
  int sizes[] = {24, 32, 36, 40, 48, 60, 64, 72, 96}, n = 0, count = 0;
  if (argc < 3)
    return 2;
  const char *theme = argv[1], *name = theme;
  struct hyprcursor_manager_t *m = hyprcursor_manager_create(theme);
  check(hyprcursor_manager_valid(m) && argc > 1);
  for (unsigned s = 0; s < sizeof(sizes) / sizeof(*sizes); ++s) {
    n = sizes[s];
    struct hyprcursor_cursor_style_info style = {n};
    check(hyprcursor_load_theme_style(m, style));
    for (int i = 2; i < argc; ++i) {
      int len = 0;
      name = argv[i];
      hyprcursor_cursor_image_data **hc =
          hyprcursor_get_cursor_image_data(m, name, style, &len);
      XcursorImages *xc = XcursorLibraryLoadImages(name, theme, n);
      check(hc && xc && len && len == xc->nimage);
      for (int j = 0; j < len; ++j) {
        XcursorImage *x = xc->images[j];
        hyprcursor_cursor_image_data *h = hc[j];
        check(h->size == n && (int)x->width == n && (int)x->height == n);
        if (h->hotspotX != (int)x->xhot || h->hotspotY != (int)x->yhot)
          fprintf(stderr, "Hotspot HC %d,%d XC %u,%u\n", h->hotspotX,
                  h->hotspotY, x->xhot, x->yhot);
        check(h->hotspotX == (int)x->xhot && h->hotspotY == (int)x->yhot);
        check(x->xhot < x->width && x->yhot < x->height);
        if (len > 1)
          check(len == 12 && h->delay == 84 && x->delay == 84);
        cairo_surface_flush(h->surface);
        check(cairo_image_surface_get_width(h->surface) == n &&
              cairo_image_surface_get_height(h->surface) == n);
        const unsigned char *p = cairo_image_surface_get_data(h->surface);
        for (int y = 0; y < n; ++y)
          check(!memcmp(p + y * cairo_image_surface_get_stride(h->surface),
                        &x->pixels[y * n], 4 * n));
        ++count;
      }
      if (getenv("CHECK_FALLBACK") && !strcmp(name, "left_ptr")) {
        XcursorImages *fallback = XcursorLibraryLoadImages(name, "default", n);
        check(fallback && fallback->nimage > 0 &&
              (int)fallback->images[0]->width == n &&
              (int)fallback->images[0]->height == n);
        check(!memcmp(fallback->images[0]->pixels, xc->images[0]->pixels,
                      n * n * 4));
        XcursorImagesDestroy(fallback);
      }
      XcursorImagesDestroy(xc);
      hyprcursor_cursor_image_data_free(hc, len);
    }
    hyprcursor_style_done(m, style);
  }
  hyprcursor_manager_free(m);
  printf("Matched %d names across 9 sizes and %d frames in libhyprcursor and "
         "libXcursor.\n",
         argc - 2, count);
  return 0;
}
