// Maplepreneur: Lakeside. All staging is in coordinates of the 3840 x 2160 artwork.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <png.h>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
constexpr double tau = 6.283185307179586, seconds = 20;
constexpr int fps = 24, frames = fps * 20;
double sat(double x) { return clamp(x, 0., 1.); }
double ease(double a, double b, double x) {
  double k = sat((x - a) / (b - a));
  return k * k * (3 - 2 * k);
}
double mix(double a, double b, double t) { return a + (b - a) * t; }
double sq(double a) { return a * a; }
double rand01(unsigned n) {
  n ^= n >> 16;
  n *= 0x7feb352d;
  n ^= n >> 15;
  n *= 0x846ca68b;
  n ^= n >> 16;
  return n / 4294967296.;
}
double noise(int i, int stream = 0) { return rand01(unsigned(i) + unsigned(stream) * 63413); }
double gust(double t) { return .5 * sin(3 * t + .6) + .29 * sin(5 * t + 2.2) + .21 * sin(8 * t - 1.6); }
struct P {
  double x, y;
};
using Poly = vector<P>;
struct RGB {
  uint8_t r, g, b;
};
using u8 = uint8_t;
u8 ch(double x) { return u8(clamp(x + .5, 0., 255.)); }
RGB color(double r, double g, double b) { return {ch(r), ch(g), ch(b)}; }
RGB blend(RGB a, RGB b, double k) { return color(mix(a.r, b.r, k), mix(a.g, b.g, k), mix(a.b, b.b, k)); }
RGB add(RGB a, double r, double g, double b) { return color(a.r + r, a.g + g, a.b + b); }
struct Image {
  int w = 0, h = 0;
  vector<RGB> v;
  RGB &operator()(int x, int y) { return v[y * w + x]; }
  RGB at(double x, double y) const {
    x = clamp(x, 0., w - 1.001);
    y = clamp(y, 0., h - 1.001);
    int a = int(x), b = int(y);
    auto q = v.data() + b * w + a;
    return blend(blend(*q, q[1], x - a), blend(q[w], q[w + 1], x - a), y - b);
  }
  void read(const char *path) {
    png_image im{};
    im.version = PNG_IMAGE_VERSION;
    if (!png_image_begin_read_from_file(&im, path))
      throw runtime_error(path);
    w = im.width;
    h = im.height;
    im.format = PNG_FORMAT_RGB;
    v.resize(w * h);
    if (!png_image_finish_read(&im, nullptr, v.data(), 0, nullptr))
      throw runtime_error(im.message);
    png_image_free(&im);
  }
  void write(const char *path) {
    png_image im{};
    im.version = PNG_IMAGE_VERSION;
    im.flags = PNG_IMAGE_FLAG_FAST;
    im.width = w;
    im.height = h;
    im.format = PNG_FORMAT_RGB;
    if (!png_image_write_to_file(&im, path, 0, v.data(), 0, nullptr))
      throw runtime_error(path);
  }
};
Image original, scene, out;
double offsetX = 0, offsetY = 0, S = 1;
int W, H;
bool portrait;
double X(int i) { return offsetX + (i + .5) / S - .5; }
double Y(int j) { return offsetY + (j + .5) / S - .5; }
double sx(double x) { return (x + .5 - offsetX) * S - .5; }
double sy(double y) { return (y + .5 - offsetY) * S - .5; }
int ix(double x) { return clamp(int(ceil(sx(x))), 0, W); }
int iy(double y) { return clamp(int(ceil(sy(y))), 0, H); }
double line(const Poly &p, double a) {
  if (a <= p.front().x)
    return p.front().y;
  size_t i = 1;
  for (; i < p.size(); i++)
    if (a <= p[i].x)
      break;
  if (i == p.size())
    return p.back().y;
  return mix(p[i - 1].y, p[i].y, (a - p[i - 1].x) / (p[i].x - p[i - 1].x));
}
// Recover the banded sunset behind the chimney plume, before lighting the new particles.
void sky() {
  Poly left = {{0, 298},  {52, 244}, {118, 211}, {178, 180}, {265, 146}, {310, 107},
               {373, 79}, {452, 64}, {483, 66},  {516, 83},  {524, 83}};
  Poly right = {{0, 414},   {54, 447},  {172, 449}, {216, 405}, {280, 398}, {327, 347},
                {356, 321}, {395, 298}, {441, 226}, {489, 178}, {520, 148}};
  for (int j = iy(287); j < iy(814); j++) {
    double y = Y(j) - 287, xl = line(left, y), xr = line(right, y);
    RGB a = scene.at(sx(2625 + xl - 4), j), b = scene.at(sx(2625 + xr + 4), j);
    for (int i = ix(2625 + xl); i < ix(2625 + xr); i++) {
      double x = X(i) - 2625;
      double roof = line({{83, 524}, {103, 519}, {116, 517.5}, {144, 517.5}}, x);
      double k = ease(0, 17, y) * ease(0, 12, x - xl) * ease(0, 11, xr - x) * ease(-.6, 1.2, roof - y);
      if (y >= 489)
        k = ease(0, 5, x - xl) * ease(0, 6, xr - x) * ease(-.6, 1.2, roof - y);
      double grain = rand01(j * W + i) * 2.5 - 1.25;
      scene(i, j) = blend(scene(i, j), add(blend(a, b, (x - xl) / (xr - xl)), grain, grain, grain), k);
    }
  }
}
// Wind carries successive clouds east as the stove exhaust cools. Each cloud
// contains rotating eddies. Back, body and sunward rim are lit independently.
struct Puff {
  double x, y, r, alpha, phase, shade;
  int id;
};
vector<Puff> plumes(double t) {
  vector<Puff> p;
  constexpr int n = 74;
  for (int i = 0; i < n; i++) {
    double e = (i + .42 * noise(i, 1)) / n;
    double age = t / tau - e;
    age -= floor(age);
    age *= seconds;
    if (age > 8.7)
      continue;
    double v = age / 8.7;
    double heat = sin(e * 5 * tau + .7) * .6 + sin(e * 9 * tau) * .4;
    double h = age * (69. - age * .97) + sin(age * 1.31 + e * tau * 7) * v * 9;
    double x = 2730 + (.31 + .237 * ease(0, 260, h)) * h +
               (26 * gust(t - v * 1.7) + 9 * sin(t * 5 - v * 18 + .7) + 7 * sin(e * 13 * tau)) *
                   ease(0, 255, h) +
               3.5 * sin(t * 7 - v * 20) * ease(0, 65, h);
    double y = 808 - h;
    double R = (9 + sqrt(v) * 35 + 14 * v) * (.74 + noise(i, 3) * .52 + .12 * heat);
    double A = ease(0, .22, age) * ease(8.65, 4.15, age) * (.73 + .24 * heat);
    double theta = noise(i, 4) * tau + age * (.5 + noise(i, 5) * .29);
    p.push_back({x, y, R, A, v, 0, i});
    for (int k = 0; k < 4; k++) {
      double q = theta + k * 2.39996;
      double s = R * (.62 + .73 * noise(i, 19 + k));
      p.push_back({x + s * cos(q), y + s * .78 * sin(q), R * (.23 + .40 * noise(i, 7 + k)),
                   A * (.55 + .4 * noise(i, 11 + k)), v, noise(i, 26 + k) * .26 - .13,
                   i * 10 + 100 + k});
    }
  }
  for (int i = 0; i < 9; i++) {
    double h = 3.5 * i;
    p.push_back({2730 + 0.29 * h + 1.7 * sin(6 * t - .12 * h), 808 - h, 9. + 2 * sin(10 * t - h * .19),
                 .58 * ease(32, 6, h), h / 530., .09, 3500 + i});
  }
  sort(p.begin(), p.end(), [](auto a, auto b) { return a.phase > b.phase; });
  return p;
}
void smoke(double t) {
  // Sample a density and light volume on the same scale as the painted pixels.
  constexpr int x0 = 2656, y0 = 237, nx = 504, ny = 580;
  struct V {
    float d = 0, l = 0;
  };
  static vector<V> density(nx * ny);
  fill(density.begin(), density.end(), V{});
  auto particles = plumes(t);
  for (auto p : particles) {
    double v = p.phase;
    double cell = 6.5 + 12 * v + 2 * noise(p.id, 8), r = p.r;
    double side =
        (p.x - (2730 + (.31 + .237 * ease(0, 260, 808 - p.y)) * (808 - p.y) +
                (26 * gust(t - v * 1.7) + 9 * sin(t * 5 - v * 18 + .7)) * ease(0, 255, 808 - p.y))) /
        (16 + v * 47);
    for (int a = -7; a <= 7; a++)
      for (int b = -7; b <= 7; b++) {
        double u = a * cell / r, w = b * cell / (r * 1.04);
        double d = sq(u) + sq(w);
        double seed = noise(p.id * 137 + a * 11 + b, 13);
        if (d > 1.0 + (seed - .5) * .51)
          continue;
        double light = sat(.52 - side * .32 - u * .48 - w * .14 + p.shade + .22 * (seed - .5));
        double opacity = p.alpha * (1. - d * .54) * (.58 + .2 * seed);
        double x = p.x - x0 + cell * (a - .5), y = p.y - y0 + cell * (b - .5);
        int istart = max(0, (int)floor(x)), istop = min(nx, (int)ceil(x + cell));
        for (int j = max(0, (int)floor(y)); j < min(ny, (int)ceil(y + cell)); j++) {
          double fy = min(j + 1., y + cell) - max(double(j), y);
          for (int i = istart; i < istop; i++) {
            V &a = density[j * nx + i];
            double f = opacity * fy * (min(i + 1., x + cell) - max(double(i), x));
            a.d += f;
            a.l += f * light;
          }
        }
      }
  }
  for (int j = iy(y0); j < iy(y0 + ny - 1); j++) {
    double y = Y(j), v = (809 - y) / 530.;
    double fade = ease(243, 332, y);
    for (int i = ix(x0); i < ix(x0 + nx - 1); i++) {
      double x = X(i);
      V a = density[int(y - y0) * nx + int(x - x0)];
      if (a.d < .002)
        continue;
      double side = a.l / a.d;
      double k = (1 - exp(-a.d * 1.44)) * .97 * fade * ease(3125, 3067, x) * ease(2674, 2711, x);
      k *= ease(807.5 + max(0., 2735 - x) * .115, 804 + max(0., 2735 - x) * .115, y);
      double tint = .4 * ease(.28, .72, side) + .30 * ease(.48, .56, side) + .3 * ease(.65, .73, side);
      RGB violet = blend({134, 66, 105}, {110, 60, 107}, v);
      RGB gold = blend({255, 190, 104}, {238, 145, 124}, ease(.10, .80, v));
      RGB lit = blend(violet, gold, tint);
      lit = blend(lit, {255, 224, 145}, ease(.69, .91, side) * (.79 - .5 * v));
      k *= (1 - .51 * v) * (.83 + .17 * tint);
      out(i, j) = blend(out(i, j), lit, k);
    }
  }
}
bool inside(const Poly &p, double x, double y) {
  bool b = false;
  for (int i = 0, j = p.size() - 1; i < (int)p.size(); j = i++) {
    auto a = p[i], c = p[j];
    if ((a.y > y) != (c.y > y) && x < (c.x - a.x) * (y - a.y) / (c.y - a.y) + a.x)
      b = !b;
  }
  return b;
}
struct Layer {
  int x0, y0, w, h;
  double ax, ay, wind;
  int id;
  vector<float> m;
  Layer(double x, double y, Poly path, P pivot, int num, double swing)
      : ax(x + pivot.x), ay(y + pivot.y), wind(swing), id(num) {
    double a = 1e4, b = 1e4, c = -1e4, d = -1e4;
    for (auto q : path) {
      a = min(a, q.x);
      b = min(b, q.y);
      c = max(c, q.x);
      d = max(d, q.y);
    }
    x0 = ix(x + a - 25);
    y0 = iy(y + b - 25);
    w = ix(x + c + 25) - x0;
    h = iy(y + d + 25) - y0;
    if (w < 2 || h < 2) {
      w = h = 0;
      return;
    }
    m.assign(h * w, 0);
    vector<int> near(w * h, -1);
    vector<int> queue;
    queue.reserve(w * h);
    for (int j = 0; j < h; j++)
      for (int i = 0; i < w; i++) {
        int idx = j * w + i;
        RGB co = original(x0 + i, y0 + j);
        double k = 1;
        if (id)
          k = id <= 10 ? ease(9, 40, co.r - co.b) : ease(15, 59, co.r - co.b);
        if (k > 0 && inside(path, X(x0 + i) - x, Y(y0 + j) - y))
          m[idx] = k;
        if (!m[idx])
          near[idx] = idx;
      }
    // Grow adjacent background into the slim areas revealed by each moving silhouette.
    for (int j = 1; j < h - 1; j++)
      for (int i = 1; i < w - 1; i++) {
        int z = j * w + i;
        if (near[z] >= 0 && (m[z - 1] + m[z + 1] + m[z - w] + m[z + w] > 0))
          queue.push_back(z);
      }
    for (size_t at = 0; at < queue.size(); at++) {
      int p = queue[at], i = p % w, j = p / w;
      for (int n : {-1, 1, -w, w, -w - 1, -w + 1, w - 1, w + 1}) {
        int z = p + n;
        if (z < 0 || z >= w * h || abs(z % w - i) > 1 || near[z] != -1)
          continue;
        int src = near[p];
        near[z] = src;
        queue.push_back(z);
        int dx = src % w - i, dy = src / w - j;
        double scale = 2.5 * S / max(1., hypot(dx, dy));
        int rx = clamp(int(round(src % w + dx * scale)), 0, w - 1);
        int ry = clamp(int(round(src / w + dy * scale)), 0, h - 1);
        RGB bg = original(x0 + src % w, y0 + src / w);
        if (!m[ry * w + rx])
          bg = original(x0 + rx, y0 + ry);
        RGB &px = scene(x0 + z % w, y0 + z / w);
        px = blend(px, bg, min(1., 2. * m[z]));
      }
    }
    // Supersampled alpha edge.
    auto input = m;
    for (int j = 1; j < h - 1; j++)
      for (int i = 1; i < w - 1; i++) {
        int p = j * w + i;
        m[p] = .52 * input[p] + .12 * (input[p - 1] + input[p + 1] + input[p - w] + input[p + w]);
      }
  }
  void draw(double angle, double dx, double dy, double sunlight) {
    double c = cos(angle), s = sin(angle);
    double u = sx(ax), v = sy(ay);
    for (int j = 0; j < h; j++) {
      double rx = (x0 - u - dx * S), ry = (y0 + j - v - dy * S);
      double px = c * rx + s * ry + u - x0, py = -s * rx + c * ry + v - y0;
      for (int i = 0; i < w; i++, px += c, py -= s) {
        if (px < 0 || py < 0 || px >= w - 1 || py >= h - 1)
          continue;
        int a = int(px), b = int(py), q = b * w + a;
        double k = mix(mix(m[q], m[q + 1], px - a), mix(m[q + w], m[q + w + 1], px - a), py - b);
        if (k < .001)
          continue;
        RGB co = original.at(x0 + px, y0 + py);
        double d = sunlight * ease(24, 192, co.r);
        RGB &dest = out(x0 + i, y0 + j);
        dest = blend(dest, add(co, d * .71, d, d * .31), k);
      }
    }
  }
};
vector<Layer> leaves;
vector<Layer> canoe;
void objects() {
  // Leaves have their own petiole, moment of inertia and response to the common wind.
  auto branch = [](P pivot, Poly p, double amp) {
    leaves.emplace_back(2140, 0, p, pivot, leaves.size() + 1, amp);
  };
  branch(
      {207, 32},
      {{58, -6}, {139, -6}, {205, 6}, {201, 25}, {187, 29}, {188, 50}, {200, 72}, {164, 124}, {75, 114}},
      .034);
  branch({279, 24}, {{207, 51}, {229, 53}, {261, 21}, {290, 26}, {303, 115}, {235, 146}, {208, 95}},
         .029);
  branch({361, 216},
         {{218, 310},
          {223, 179},
          {319, 176},
          {358, 194},
          {402, 181},
          {401, 209},
          {377, 213},
          {413, 240},
          {414, 306},
          {341, 334},
          {261, 329}},
         .061);
  branch({503, 116},
         {{404, 159},
          {356, 158},
          {333, 82},
          {474, 43},
          {495, 63},
          {503, 117},
          {483, 142},
          {454, 214},
          {395, 242},
          {386, 209}},
         .036);
  branch({501, 142}, {{458, 188}, {498, 143}, {535, 185}, {525, 244}, {489, 311}, {445, 256}}, .029);
  branch({670, 230},
         {{547, 226},
          {621, 211},
          {658, 228},
          {672, 226},
          {686, 232},
          {733, 260},
          {704, 338},
          {613, 356},
          {557, 316}},
         .057);
  branch({915, 174},
         {{798, 265}, {801, 197}, {845, 157}, {884, 165}, {914, 165}, {931, 186}, {867, 270}}, .045);
  branch({1041, 295},
         {{930, 393},
          {940, 268},
          {1008, 259},
          {1032, 284},
          {1051, 259},
          {1069, 281},
          {1052, 296},
          {1068, 331},
          {1051, 397}},
         .078);
  branch({1138, 190},
         {{967, 246},
          {998, 162},
          {1056, 133},
          {1105, 146},
          {1137, 187},
          {1112, 229},
          {1092, 238},
          {1043, 245}},
         .026);
  branch({1161, 285}, {{1100, 395}, {1115, 320}, {1149, 290}, {1164, 278}, {1227, 313}, {1234, 395}},
         .039);
  auto crown = [](P pivot, Poly p, double amp) {
    leaves.emplace_back(2930, 525, p, pivot, leaves.size() + 1, amp);
  };
  crown({292, 294},
        {{145, 295}, {203, 203}, {299, 198}, {327, 242}, {289, 292}, {296, 324}, {250, 372}, {165, 380}},
        .040);
  crown({412, 210}, {{320, 232}, {318, 123}, {449, 93}, {447, 171}, {410, 215}, {378, 224}}, .035);
  crown({573, 150}, {{459, 133}, {488, 24}, {596, 6}, {638, 36}, {614, 118}, {559, 151}, {497, 167}},
        .027);
  crown({128, 487},
        {{-14, 514},
         {-9, 445},
         {89, 396},
         {152, 388},
         {180, 440},
         {127, 490},
         {128, 502},
         {109, 548},
         {43, 565}},
        .039);
  if (!portrait)
    canoe.emplace_back(1630, 1630,
                       Poly{{56, 51},   {60, 48},   {65, 48},   {64, 55},   {70, 58},   {101, 62},
                            {122, 67},  {167, 75},  {212, 78},  {262, 83},  {293, 85},  {335, 88},
                            {344, 90},  {367, 83},  {383, 77},  {401, 72},  {424, 60},  {438, 47},
                            {443, 45},  {448, 51},  {458, 81},  {461, 99},  {460, 126}, {456, 138},
                            {451, 151}, {444, 161}, {432, 167}, {418, 168}, {392, 168}, {338, 167},
                            {300, 164}, {253, 161}, {199, 155}, {163, 151}, {104, 146}, {81, 143},
                            {79, 134},  {72, 130},  {61, 115},  {57, 102}},
                       P{257, 137}, 0, 0.);
}
void breeze(double t) {
  for (auto &l : leaves) {
    double q = t - .00018 * (l.ax - 2200) - .000055 * l.ay;
    double p = tau * noise(l.id, 46);
    double w = gust(q), s = .6 + .36 * sin(2 * q - .8);
    double swing = .89 * w + s * (.29 * sin((9 + l.id % 4) * q + p) + .125 * sin(17 * q + 2 * p));
    l.draw(l.wind * swing, .78 * w, .36 * sin(6 * q + p), 8 * swing + 2.8 * sin(11 * q + p));
  }
}
// The shore and jetty occlude waves and specular reflections. Sample
// projected ripples in bands that get smaller towards the far shore.
struct Tile {
  int x0, x1, y0, y1;
  double u, v, x, y, glow, gold, fire, pink, phase;
};
vector<Tile> lake;
vector<int> bank, nearBank;
// A second interval represents the visible water on the far side of the dock.
vector<int> inlet, inletEnd;
int margin = 0;
double hullBottom(double x) {
  static const Poly shape = {{75, 143},  {135, 148}, {224, 157}, {318, 165},
                             {387, 168}, {430, 167}, {452, 152}};
  return 1630 + line(shape, x - 1630);
}
void waterSetup() {
  const Poly farshore = {{0, 39},     {217, 39},   {220, 28},   {409, 28},   {726, 29},   {977, 30},
                         {1090, 151}, {1204, 151}, {1208, 163}, {1270, 168}, {1455, 168}, {1458, 186},
                         {1501, 193}, {1504, 198}, {1549, 199}, {1551, 202}, {1748, 204}, {1750, 223},
                         {1780, 228}, {1899, 230}, {1920, 231}};
  const Poly foreground = {
      {-136, 30}, {-115, 87}, {-91, 88},  {-86, 56},  {-79, 91},  {-61, 85},  {-53, 113}, {-41, 104},
      {-22, 140}, {-6, 115},  {0, 156},   {19, 193},  {63, 198},  {82, 205},  {132, 222}, {173, 239},
      {200, 220}, {210, 251}, {238, 261}, {244, 292}, {270, 298}, {303, 291}, {318, 306}, {368, 320},
      {381, 284}, {395, 322}, {412, 326}, {429, 324}, {443, 348}, {471, 368}, {475, 380}, {1920, 382}};
  bank.resize(W);
  nearBank.resize(W);
  inlet.assign(W, 0);
  inletEnd.assign(W, 0);
  // A few isolated points in the painting are direct highlights. Remove their
  // static contribution here, then let moving facets catch the same light.
  auto unlight = [](double x, double y, double rx, double ry) {
    for (int j = iy(y - ry); j < iy(y + ry); ++j) {
      auto left = original.at(sx(x - rx - 2), j), right = original.at(sx(x + rx + 2), j);
      for (int i = ix(x - rx); i < ix(x + rx); ++i) {
        double a = (X(i) - x) / rx, b = (Y(j) - y) / ry;
        auto bg = blend(left, right, .5 + .5 * a);
        scene(i, j) = blend(scene(i, j), bg, ease(1., .69, max(abs(a), abs(b))));
      }
    }
  };
  unlight(1335, 2120, 15, 10);
  unlight(1336, 1980, 12, 7);
  unlight(1102, 2010, 13, 8);
  unlight(2074, 1907, 11, 10);
  unlight(2522, 2117, 11, 8);
  unlight(2522, 2153, 13, 11);
  for (int i = 0; i < W; i++) {
    double x = X(i) * .5;
    double u = 2 * x;
    bank[i] = iy(1420 + 2 * line(farshore, x));
    if (u >= 1507 && u < 2220) {
      // Follow the tops of the posts, the projecting plank and the rock shelf.
      if (u < 2007) {
        inlet[i] = bank[i];
        double edge = u < 1530 ? 1650 : 1643;
        if ((u >= 1530 && u < 1565) || (u >= 1616 && u < 1652) || (u >= 1842 && u < 1879))
          edge = 1575;
        if (u >= 1879)
          edge = line({{1879, 1615},
                       {1906, 1599},
                       {1939, 1595},
                       {1940, 1574},
                       {1969, 1574},
                       {1970, 1554},
                       {1980, 1550},
                       {1983, 1527},
                       {2006, 1480}},
                      u);
        inletEnd[i] = iy(edge);
      }
      double start = 1695;
      if (u < 1530)
        start = 1695;
      else if (u < 1568 || (u >= 1614 && u < 1654))
        start = 1753;
      else if (u < 1614)
        start = 1703;
      else if (u >= 1839 && u < 1880)
        start = 1736;
      else if (u >= 1935 && u < 1977)
        start = 1734;
      else if (u >= 2080)
        start = 1723;
      bank[i] = iy(start);
    }
    nearBank[i] = iy(1420 + 2 * line(foreground, x));
  }
  int row = 0;
  for (int j = iy(1460); j < H;) {
    double y = Y(j), z = sat((y - 1460) / 700.);
    int h = max(1, int(round((3 + z * 4.8) * S * (.7 + .58 * noise(row, 55)))));
    double q = log(1 + z * 3.1) * 54, off = noise(row, 79);
    int count = 0;
    for (int i = 0; i < W;) {
      int w = max(1, int(round(S * (9 + 8 * z) * (.56 + noise(count + row * 791, 22)))));
      double x = X(i + w / 2);
      // Keep edge tiles even when only one column crosses the waterline.
      if (x >= -300 && (x < 2240 || j + h >= iy(1710))) {
        double sun = exp(-sq((x - 1329) / (152 + 97 * z))), core = exp(-sq((x - 1329) / (43 + 21 * z)));
        double fire = exp(-sq((x - 2525) / 125)) + .38 * exp(-sq((x - 2242) / 68)) +
                      .44 * exp(-sq((x - 2740) / 53));
        double maple = exp(-sq((x - 3092) / 300)) * ease(1810, 2090, y);
        double glint = exp(-sq((x - 1329) / (327 + 130 * z)));
        lake.push_back({i, min(W, i + w), j, min(H, j + h), x * .01, q + .12 * off, x, y, glint,
                        sun + .5 * core, fire, maple, off});
      }
      i += w;
      count++;
    }
    j += h;
    row++;
  }
  if (portrait)
    return;
  int anchor = margin + 1630;
  // Rebuild the sliver of lake and dock the hull uncovers as it pitches.
  const Poly rim = {{54, 50},  {60, 48},  {65, 48},  {69, 56},  {100, 61}, {125, 66}, {166, 74},
                    {212, 77}, {262, 82}, {294, 85}, {330, 87}, {343, 89}, {367, 82}, {383, 76},
                    {402, 70}, {423, 59}, {438, 46}, {445, 45}, {449, 53}, {457, 75}, {461, 97}};
  for (int x = 54; x <= 461; x++) {
    int top = int(line(rim, x));
    for (int y = top - 5; y <= top + 13; y++)
      scene(anchor + x, 1630 + y) = original(anchor + x, 1630 + top - 6);
  }
  Poly side = {{46, 55}, {52, 55}, {101, 55}, {114, 58}, {129, 68}, {135, 77}, {143, 79}};
  for (int y = 44; y < 145; y++) {
    double l = line(side, y);
    for (int x = int(l) - 4; x < l + 15; x++) {
      if (y < 57 && x > 66)
        continue;
      scene(x + anchor, y + 1630) = original(anchor + int(l) - 9, 1630 + y);
    }
  }
  for (int x = 60; x <= 450; x++) {
    double b = hullBottom(x + 1630);
    int r = int(b + .5);
    if (x < 80)
      continue;
    for (int y = r - 14; y <= r + 6; y++) {
      RGB c = original(anchor + x, r + 10);
      scene(x + anchor, y) = blend(c, {38, 12, 33}, .44 * ease(r + 6, r - 8, y));
    }
  }
}
struct Pose {
  double dx, dy, roll;
};
Pose floating(double t) {
  // Buoyancy responds to a slower swell, with delayed pitch and a faint
  // lateral pull against the mooring. Frequencies close exactly over the loop.
  double envelope = .82 + .17 * cos(2 * t + .9);
  return {3.7 * sin(3 * t + .6) + 1.54 * cos(5 * t - .22) + .83 * sin(9 * t + .2),
          envelope * (3.78 * sin(6 * t + .8) + 1.7 * sin(9 * t + .62) + .91 * cos(4 * t + 2.7)),
          envelope * (.0112 * cos(6 * t - .48) + .0074 * sin(7 * t + 2.1) + .003 * sin(11 * t - .2))};
}
void reflection(double t, Pose b) {
  for (int j = 1760; j < 1927; j++) {
    double band = floor((j - 1740) / 6.);
    for (int i = 1662; i < 2114; i++) {
      double u = i - b.dx, base = hullBottom(u), z = j - base;
      if (z < -13)
        continue;
      double shift = b.dy + b.roll * (u - 1887);
      double crest =
          .65 * sin(.88 * band - 9 * t + .009 * i) + .35 * sin(1.67 * band - 11 * t - .013 * i + .4);
      double fade = ease(1666, 1689, i) * ease(2107, 2086, i) * ease(-12, 0, z) * ease(146, 80, z);
      double wave = ease(1, 75, z);
      double drift = 6.8 * crest * wave + 2.4 * sin(8 * t + band * .44) * wave;
      double dy = (shift + 2.2 * wave * crest) * (1. - .46 * wave);
      RGB mirror = scene.at(u + margin - drift, j - dy);
      RGB a = blend(scene(i + margin, j), mirror, fade);
      double shadow =
          ease(1692, 1714, u) * ease(2088, 2056, u) * ease(-13, -5, z - shift) * ease(13, 1, z - shift);
      out(i + margin, j) = blend(a, {28, 8, 34}, shadow * (.72 + .06 * crest));
    }
  }
}
void water(double t, Pose b) {
  if (!portrait)
    reflection(t, b);
#pragma omp parallel for schedule(static) num_threads(4)
  for (int k = 0; k < (int)lake.size(); k++) {
    auto &q = lake[k];
    double u = q.u, v = q.v;
    // Several travelling wave trains. Long swells, oblique ripples and capillary glints.
    double A = sin(v * 1.15 + u * .95 - 6 * t + .52 * sin(u * .8 + 2 * t));
    double B = sin(v * 2.37 - u * 2.2 - 9 * t + .61 * sin(u * .68 + v * .29 + 3 * t));
    double C = sin(v * 3.16 + u * 3.15 - 11 * t + .87 * sin(u * .79 + 4 * t));
    double D = sin(v * 5.42 - u * 4.66 - 13 * t + 1.6 * q.phase);
    double n = .42 * A + .30 * B + .19 * C + .09 * D;
    double shade = .56 * A - .31 * B + .17 * C;
    double lobe = ease(.25, .87, n);
    double line = ease(.63, .96, .55 * B + .35 * C + .1 * D);
    double dark = ease(-.17, -.88, n);
    double sun = q.gold, fire = q.fire, red = q.pink;
    double caustic = .74 * lobe + .46 * line;
    double r = (.5 * shade + .5 * n) * (9 + sun * 25 + fire * 18) +
               caustic * (13 + q.glow * 21 + sun * 50 + fire * 71 + red * 48);
    double g =
        n * (4 + sun * 18 + fire * 12) + caustic * (6 + q.glow * 14 + sun * 52 + fire * 48 + red * 5);
    double blue = n * 5 + caustic * (13 - 5 * red + sun * 14 + fire * 4);
    double shadow = dark * (.12 + sun * .137 + fire * .087);
    double boat = ease(210, 0, abs(q.x - 1888)) * ease(142, 0, abs(q.y - 1795));
    if (boat > .02) {
      double ripple = sin(.37 * (q.y - b.dy - 1790) - 8 * t - .032 * abs(q.x - 1890 - b.dx));
      r += boat * 15 * ripple;
      g += boat * 3 * ripple;
      blue += boat * 7 * ripple;
    }
    // Project the painted light field through the local wave slope. Nearer
    // facets travel farther. Vary the ray across each band to prevent seams.
    double depth = sat((q.y - 1460) / 700.);
    double T = u * 1.13 + v * .87 - 5 * t + .34 * sin(.62 * u + 2 * t);
    double R = v * 1.78 - u * .94 - 8 * t;
    double wind = sin(T), cross = cos(R);
    double amp = S * (5.5 + 12 * depth);
    double xSlope = (.52 * wind + .37 * cross + .16 * B + .10 * C),
           ySlope = (.62 * A + .26 * B + .12 * D);
    double dxSlope = .0059 * cos(T) + .0035 * sin(R);
    // The reflection beneath the canoe already tracks the hull separately.
    double hull =
        ease(1630, 1695, q.x) * ease(2144, 2088, q.x) * ease(1740, 1798, q.y) * ease(1934, 1866, q.y);
    for (int i = q.x0; i < q.x1; i++) {
      double shiftX = amp * (xSlope + dxSlope * (X(i) - q.x));
      double shiftY = S * (1.35 + depth * 2.1) * ySlope;
      double farWeight = 1 - hull;
      auto surface = [&](int top, int bottom, bool rear) {
        int lo = max(q.y0, top), hi = min(q.y1, bottom);
        if (lo >= hi)
          return;
        double sampleX = clamp(i + shiftX, 0., W - 1.01);
        int a = int(sampleX), b = a + 1;
        const auto &starts = rear ? inlet : bank;
        const auto &ends = rear ? inletEnd : nearBank;
        int start = max(starts[a], starts[b]), end = min(ends[a], ends[b]);
        for (int j = lo; j < hi; j++) {
          double edge = min(double(j - top) + .5, double(bottom - j));
          double f = sat(edge / (9 * S));
          RGB &p = out(i, j);
          double sampleY = j + shiftY;
          if (sampleY >= start && sampleY < end - 1) {
            double response = (rear ? .72 : farWeight) * ease(0, 10 * S, edge);
            p = blend(p, scene.at(sampleX, sampleY), response);
          }
          p = add(p, (r - shadow * p.r) * f, (g - shadow * p.g) * f, (blue - shadow * p.b * .58) * f);
        }
      };
      surface(bank[i], nearBank[i], false);
      if (inletEnd[i])
        surface(inlet[i], inletEnd[i], true);
    }
  }
}
// Passing wave facets catch a sliver of the disc or the window. Draw each
// glint in a few broken steps, longer and more widely spaced in the foreground.
void glints(double t) {
  for (int i = 0; i < 526; i++) {
    double r = noise(i, 173);
    int type = i < 275 ? 0 : i < 388 ? 1 : i < 460 ? 2 : 3;
    double a = t / tau * (3 + (i % 5)) + noise(i, 108);
    a -= floor(a);
    if (a > .48)
      continue;
    a /= .48;
    double k = ease(0, .46, a) * ease(1, .46, a);
    double y = (type == 0   ? 1478
                : type == 1 ? 1784
                : type == 2 ? 1810
                            : 1765) +
               (type == 0   ? 669
                : type == 1 ? 363
                : type == 2 ? 329
                            : 76) *
                   r;
    double z = sat((y - 1460) / 706.);
    double x = (type == 0   ? 1328
                : type == 1 ? 2522
                : type == 2 ? 3153
                            : 1876) +
               (noise(i, 201) + noise(i, 475) - 1) * (type == 0   ? 347
                                                      : type == 1 ? 209
                                                      : type == 2 ? 329
                                                                  : 289);
    double q = .76 + .38 * noise(i, 321);
    if (i >= 510) {
      type = i < 518 ? 0 : 1;
      x = (type == 0 ? 1334 : 2522) + 46 * (noise(i, 320) - .5);
      y = 2116 + 36 * (noise(i, 323) - .5);
      q *= .83;
    }
    double sign = noise(i, 203) > .5 ? 1 : -1;
    y += (a - .5) * (3 + z * 10) * q;
    x += sign * (a - .5) * (27 + z * 18) * q;
    if (type == 3 && x > 1690 && x < 2086 && y < hullBottom(x) + 16)
      continue;
    double w = (type == 0 ? 15 + noise(i, 249) * 76 : 11 + noise(i, 248) * 39) * (.21 + .84 * sqrt(k)) *
               (.6 + .72 * z);
    double h = (1.7 + noise(i, 58) * 3.9) * (.69 + .57 * z);
    RGB hue = type == 0   ? (abs(x - 1328) < 100 ? RGB{255, 241, 159} : RGB{255, 151, 88})
              : type == 1 ? RGB{255, 181, 80}
              : type == 2 ? RGB{255, 69, 95}
                          : RGB{255, 127, 91};
    double intensity = (type == 0 ? .71 : type == 1 ? .56 : type == 2 ? .37 : .49) * k * q;
    for (int n = 0; n < 3; n++) {
      double xc = n == 0 ? x : n == 1 ? x - .73 * w : x + .67 * w;
      double width = n == 0 ? w : n == 1 ? .25 * w : .13 * w;
      int x1 = ix(xc - .5 * width), x2 = ix(xc + .5 * width);
      double yy = sy(y + (n == 0 ? 0 : n == 1 ? .22 : -.3) * h), half = .5 * h * S * (n == 0 ? 1 : .75);
      for (int ix = x1; ix < x2; ix++)
        for (int j = max(0, int(floor(yy - half))); j < min(H, int(ceil(yy + half))); j++) {
          if (!((j >= bank[ix] && j < nearBank[ix]) || (j >= inlet[ix] && j < inletEnd[ix])))
            continue;
          double alpha =
              sat(min(j + 1., yy + half) - max(double(j), yy - half)) * intensity * (n == 0 ? 1 : .66);
          out(ix, j) = blend(out(ix, j), hue, alpha);
        }
    }
  }
}
int main(int argc, char **argv) {
  if (argc < 3)
    return 1;
  original.read(argv[1]);
  W = original.w;
  H = original.h;
  if (!(((W == 3840 || W == 6496) && H == 2160) || (W == 2160 && H == 3840))) {
    fprintf(stderr, "Use the original 4K Lakeside desktop or portrait PNG.\n");
    return 1;
  }
  portrait = H > W;
  if (W == 6496) {
    margin = 2656;
    offsetX = -margin;
  }
  if (portrait) {
    offsetX = 2808. / 1.3375;
    offsetY = -3. / 1.3375;
    S = 1.3375 * 2160 / 1629;
  }
  scene = original;
  sky();
  objects();
  waterSetup();
  bool stream = string(argv[2]) == "video";
  int stride = margin ? 2 : 1;
  for (int f = 0; f < (stream ? frames / stride : argc - 2); ++f) {
    int frame = stream ? f * stride : atoi(argv[2 + f]);
    double t = (frame % frames) * tau / frames;
    out = scene;
    smoke(t);
    breeze(t);
    auto b = floating(t);
    water(t, b);
    glints(t);
    if (!portrait)
      canoe.front().draw(b.roll, b.dx, b.dy, 0);
    if (stream) {
      if (fwrite(out.v.data(), 3, W * H, stdout) != size_t(W * H))
        return 2;
      if (f % 24 == 0)
        fprintf(stderr, "%d of %d\n", f, frames);
    } else
      out.write(((portrait ? "portrait" : "frame") + to_string(frame) + ".png").c_str());
  }
}
