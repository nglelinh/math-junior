---
layout: thtt_article
title: "Cách tìm bộ ba Pythagore với số tự nhiên"
slug: 15-cach-tim-bo-ba-pythagore-voi-so-tu-nhien
section: "Bạn đọc tìm tòi"
author: "Nguyễn Văn Hiếu (GV THCS Vĩnh Hưng, Phú Lộc, Thừa Thiên Huế)"
issue: 466
month: "04"
year: 2016
magazine_pages: "37"
pages: [39]
lang: vi
permalink: /thtt/466/15-cach-tim-bo-ba-pythagore-voi-so-tu-nhien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Một số thầy cô khi dạy bài định lí Pythagore (*Hình học 7*), thường hay lúng túng khi ra đề kiểm tra hay bài tập làm thế nào để chọn độ dài các cạnh của tam giác vuông là các số tự nhiên. Sau một thời gian tìm tòi nghiên cứu chúng tôi xin trình bày hai cách tìm bộ ba với số tự nhiên sau đây.

**Bài toán.** *Cho $\triangle ABC$; $\widehat{A} = 90^\circ$, $AB = c$; $AC = b$ và $BC = a$. Tính $a$ và $b$ theo $c$. Để tiện cho việc tìm công thức ta giả thiết rằng: $0 < c < b < a$, $3 \le c$; $b, a \in \mathbb{N}$.*

### A. Trường hợp $c$ là số lẻ

Ta có:

$$(2n + 1)^2 + \left[\frac{(2n + 1)^2 - 1}{2}\right]^2 = \left[\frac{(2n + 1)^2 - 1}{2} + 1\right]^2.$$

Do đó: $c = 2n + 1$ thì

$$b = \frac{(2n + 1)^2 - 1}{2} = \frac{c^2 - 1}{2} \qquad \text{và} \qquad a = \frac{(2n + 1)^2 + 1}{2} = \frac{c^2 + 1}{2}.$$

*Ví dụ:* với $c = 7$ thì $b = \dfrac{7^2 - 1}{2} = 24$ và $a = \dfrac{7^2 + 1}{2} = 25$. Vậy $(c; b; a) = (7; 24; 25)$.

### B. Trường hợp $c$ là số chẵn

Ta có:

$$(2n)^2 + (n^2 - 1)^2 = (n^2 + 1)^2.$$

Do đó: $c = 2n$ thì $b = n^2 - 1$ và $a = n^2 + 1$.

*Ví dụ:* với $c = 8$ thì $b = 4^2 - 1 = 15$ và $a = 4^2 + 1 = 17$. Vậy $(c; b; a) = (8; 15; 17)$.

**Tóm lại.** Ta có công thức tìm bộ ba Pythagore:

- Với $c = 2n + 1$ thì $b = \dfrac{c^2 - 1}{2}$ và $a = \dfrac{c^2 + 1}{2}$.
- Với $c = 2n$ thì $b = n^2 - 1$ và $a = n^2 + 1$ ($3 \le n;\ n \in \mathbb{N}$).

*Nhận xét.* Ta có nhiều bộ ba Pythagore khác nhau, ví dụ như: $(12, 16, 20)$, $(12, 35, 37)$, ... và cũng có nhiều cách tìm bộ ba Pythagore khác. Trên đây trình bày hai cách tìm bộ ba Pythagore với số tự nhiên. Mong quý thầy cô và các bạn đọc đóng góp thêm.
