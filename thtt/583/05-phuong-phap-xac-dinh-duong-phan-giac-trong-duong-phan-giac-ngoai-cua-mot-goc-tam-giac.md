---
layout: thtt_article
title: "Phương pháp xác định đường phân giác trong, đường phân giác ngoài của một góc tam giác"
slug: "phuong-phap-xac-dinh-duong-phan-giac-trong-duong-phan-giac-ngoai-cua-mot-goc-tam-giac"
section: "Bạn đọc tìm tòi"
author: "Trần Minh Tuấn (GV THPT Hàm Long, phường Nam Sơn, Bắc Ninh)"
issue: 583
month: 1
year: 2026
magazine_pages: "19, 42"
pages: "19, 42"
lang: vi
permalink: /thtt/583/phuong-phap-xac-dinh-duong-phan-giac-trong-duong-phan-giac-ngoai-cua-mot-goc-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

## 1. Cơ sở của phương pháp

Ta đã biết một hình bình hành có hai cạnh kề bằng nhau thì nó là hình thoi, khi đó đường chéo sẽ là tia phân giác của góc mà nó đi qua.

*Thí dụ:* Nếu $$ABCD$$ là hình thoi (với $$AB = AC$$ theo kí hiệu trên hình vẽ) thì $$\overrightarrow{AD} = \overrightarrow{AB} + \overrightarrow{AC}$$ và $$\overrightarrow{AD}$$ là tia phân giác trong của góc $$\widehat{BAC}$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art05-fig01.svg' | relative_url }}" alt="Hình thoi và tia phân giác trong góc BAC">
</figure>

## 2. Một số ví dụ

**Thí dụ 1.** *Trong mặt phẳng tọa độ $$Oxy$$, cho tam giác $$ABC$$ có $$A(0; 2), B(1; 2), C(3; 6)$$. Tìm phương trình đường phân giác trong của góc $$A$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art05-fig02.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 — Đường phân giác trong góc A">
</figure>

Ta có $$\overrightarrow{AB} = (1; 0) \Rightarrow \lvert \overrightarrow{AB} \rvert = 1$$ và $$\overrightarrow{AC} = (3; 4) \Rightarrow \lvert \overrightarrow{AC} \rvert = 5$$. Chọn hai số để $$\lvert 5\overrightarrow{AB} \rvert = \lvert 1 \cdot \overrightarrow{AC} \rvert = 5$$, khi đó lấy vectơ chỉ phương của $$AB$$ là $$\overrightarrow{u_1} = 5\overrightarrow{AB} = (5; 0)$$ và của $$AC$$ là $$\overrightarrow{u_2} = \overrightarrow{AC} = (3; 4)$$.

Theo quy tắc hình bình hành: $$\overrightarrow{u}' = \overrightarrow{u_1} + \overrightarrow{u_2} = (5; 0) + (3; 4) = (8; 4) = 4(2; 1)$$. Chọn $$\overrightarrow{u} = (2; 1)$$ là vectơ chỉ phương của đường phân giác trong góc $$A$$. Vậy phương trình đường phân giác trong $$AI$$ đi qua $$A(0; 2)$$ là:

$$\frac{x - 0}{2} = \frac{y - 2}{1} \Leftrightarrow x - 2y + 4 = 0.$$

**Thí dụ 2.** *Cho tam giác $$ABC$$ có $$AB\colon 2x - y + 4 = 0$$, $$AC\colon x - 2y - 6 = 0$$ và hai điểm $$B, C$$ thuộc trục $$Ox$$. Tìm phương trình đường phân giác ngoài của góc $$BAC$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art05-fig03.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 — Đường phân giác ngoài góc BAC">
</figure>

Tọa độ điểm $$A$$ là nghiệm của hệ $$\begin{cases} 2x - y + 4 = 0 \\ x - 2y - 6 = 0 \end{cases} \Rightarrow A\left(-\dfrac{14}{3}; -\dfrac{16}{3}\right)$$. Vì $$B, C \in Ox$$ nên $$B(-2; 0), C(6; 0)$$.

Ta có $$\overrightarrow{AB} = \left(\dfrac{8}{3}; \dfrac{16}{3}\right) \Rightarrow \lvert \overrightarrow{AB} \rvert = \dfrac{8\sqrt{5}}{3}$$ và $$\overrightarrow{AC} = \left(\dfrac{32}{3}; \dfrac{16}{3}\right) \Rightarrow \lvert \overrightarrow{AC} \rvert = \dfrac{16\sqrt{5}}{3}$$.

Chọn $$\overrightarrow{u_1} = 2\overrightarrow{AB} = \left(\dfrac{16}{3}; \dfrac{32}{3}\right)$$ và $$\overrightarrow{u_2} = \overrightarrow{AC} = \left(\dfrac{32}{3}; \dfrac{16}{3}\right)$$ (cùng độ dài $$\dfrac{16\sqrt{5}}{3}$$). Theo quy tắc hình bình hành:

$$\overrightarrow{u} = \overrightarrow{u_1} + \overrightarrow{u_2} = \left(\frac{16}{3}; \frac{32}{3}\right) + \left(\frac{32}{3}; \frac{16}{3}\right) = (16; 16).$$

Khi đó $$\overrightarrow{u}$$ là vectơ chỉ phương của đường phân giác trong. Vì đường phân giác trong và phân giác ngoài vuông góc với nhau nên vectơ chỉ phương của đường phân giác ngoài là $$\overrightarrow{v}' = (-16; 16) = 16(-1; 1)$$, chọn $$\overrightarrow{v} = (-1; 1)$$.

Vậy phương trình đường phân giác ngoài của góc $$\widehat{BAC}$$ là:

$$\frac{x + \dfrac{14}{3}}{-1} = \frac{y + \dfrac{16}{3}}{1} \Leftrightarrow x + y + 10 = 0.$$

## Bài tập tương tự

**Bài 1.** Trong mặt phẳng tọa độ $$Oxy$$, cho tam giác $$ABC$$ có $$A(1; 5), B(-4; -5), C(4; -1)$$. Tìm phương trình đường phân giác ngoài của góc $$A$$. *(Đáp số: $$y - 5 = 0$$).*

**Bài 2.** Cho tam giác $$ABC$$ có $$A(-2; -1), B(-1; 3), C(6; 1)$$. Viết phương trình đường phân giác ngoài góc $$A$$ của tam giác $$ABC$$. *(Đáp số: $$x + y + 3 = 0$$).*
