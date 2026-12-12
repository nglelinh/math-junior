---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 112 – Bài toán 114)"
issue: 584
order: 12
section: "Du lịch thế giới qua các bài toán hay"
author: "Ngô Văn Thái – Như Hoàng – Khánh Hữu"
pages: "46"
permalink: /thtt/584/du-lich-the-gioi-qua-cac-bai-toan-hay-112-114/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/photos/sec-du-lich.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 112 (Indian Mathematical Olympiad 2002)

**Đề bài.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$\dfrac{a + c}{b + c} + \dfrac{b + a}{c + a} + \dfrac{c + b}{a + b} \le \dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}.$$

**Lời giải.** Bất đẳng thức cần chứng minh tương đương với

$$\dfrac{ac - bc}{b(b + c)} + \dfrac{ba - ca}{c(c + a)} + \dfrac{cb - ab}{a(a + b)} \ge 0. \qquad (*)$$

Vì bất đẳng thức hoán vị vòng quanh theo $$a, b, c$$ nên không mất tính tổng quát giả sử $$a = \max\{a, b, c\}$$.

- **Trường hợp 1: $$b \ge c$$.** Khi đó $$ac - bc \ge 0$$, $$ba - ca \ge 0 \ge cb - ab$$ và $$a(a + b) = \max\{b(b + c),\; c(c + a),\; a(a + b)\}$$. Suy ra:

$$\dfrac{ac - bc}{b(b + c)} \ge \dfrac{ac - bc}{a(a + b)}, \qquad \dfrac{ba - ca}{c(c + a)} \ge \dfrac{ba - ca}{a(a + b)}, \qquad \dfrac{cb - ab}{a(a + b)} = \dfrac{cb - ab}{a(a + b)}.$$

Cộng vế với vế ba bất đẳng thức trên, tử số triệt tiêu bằng $$0$$ nên $$(*)$$ đúng.

- **Trường hợp 2: $$b \le c$$.** Khi đó $$ac - bc \ge 0 \ge ba - ca$$, $$cb - ab \le 0$$ và $$b(b + c) = \min\{b(b + c),\; c(c + a),\; a(a + b)\}$$. Suy ra:

$$\dfrac{ac - bc}{b(b + c)} = \dfrac{ac - bc}{b(b + c)}, \qquad \dfrac{ba - ca}{c(c + a)} \ge \dfrac{ba - ca}{b(b + c)}, \qquad \dfrac{cb - ab}{a(a + b)} \ge \dfrac{cb - ab}{b(b + c)}.$$

Cộng vế với vế rồi rút gọn ta cũng thu được $$(*)$$ đúng.

Đẳng thức xảy ra khi và chỉ khi $$b(b + c) = c(c + a) = a(a + b) \iff a = b = c$$.

*Bình luận.* Cách giải trên hoàn toàn sơ cấp và áp dụng ngay được cho bài toán mở rộng: với mọi số thực dương $$a, b, c, k$$,

$$\dfrac{ka + c}{kb + c} + \dfrac{kb + a}{kc + a} + \dfrac{kc + b}{ka + b} \le \dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}.$$

*Ngô Văn Thái (Hưng Yên)*

*Nhận xét.* Lưu ý đây là bất đẳng thức hoán vị vòng quanh (không đối xứng hoàn toàn), nên chỉ được giả sử $$a = \max\{a, b, c\}$$ chứ không được giả sử $$a \ge b \ge c$$. Hoan nghênh các bạn Đặng Sỹ Phước Đức (Hà Tĩnh) và Vũ Đức Duy (TP. Hồ Chí Minh) có lời giải đúng. — *Như Hoàng (Hà Nội)*

## Bài toán 114 (Đề nghị)

Bạn đọc hãy gửi lời giải về Tòa soạn trước ngày 31/3/2026.

**Bài toán 114.** Cho hàm số $$f$$ xác định bởi

$$f(x) = \dfrac{ax + b}{cx + d},$$

trong đó $$a, b, c, d$$ là các số thực khác $$0$$, có các tính chất $$f(19) = 19$$, $$f(97) = 97$$ và $$f(f(x)) = x$$ với mọi $$x \ne -\dfrac{d}{c}$$. Tìm miền giá trị của $$f$$.

*Khánh Hữu (Hà Nội)*
