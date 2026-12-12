---
layout: thtt_article
title: "Chứng minh một số hằng đẳng thức bằng hình học"
slug: "chung-minh-mot-so-hang-dang-thuc-bang-hinh-hoc"
section: "Bạn đọc tìm tòi"
author: "Vũ Hoàng Thái (Hà Nội)"
issue: 584
month: 2
year: 2026
magazine_pages: "18–20"
pages: "18–20"
lang: vi
permalink: /thtt/584/chung-minh-mot-so-hang-dang-thuc-bang-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Ta đã biết định lí Pythagore có nhiều cách chứng minh bằng hình học. Bài viết này trình bày cách chứng minh trực quan bằng hình học (diện tích và thể tích) cho một số hằng đẳng thức đại số quen thuộc.

## 1. $$(a + b)^2 = a^2 + b^2 + 2ab$$

Diện tích hình vuông cạnh $$a + b$$ bằng tổng diện tích của một hình vuông cạnh $$a$$, một hình vuông cạnh $$b$$ và hai hình chữ nhật kích thước $$a \times b$$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art05-fig01.svg' | relative_url }}" alt="Hình 1 — Minh họa (a+b)^2 = a^2 + b^2 + 2ab">
  <figcaption>Hình 1</figcaption>
</figure>

## 2. $$(a - b)^2 = a^2 + b^2 - 2ab$$ ($$a > b$$)

Trên Hình 2, hình vuông cạnh $$a$$ là $$ABCD$$ và hình vuông cạnh $$b$$ là $$C'ECF$$ có phần chung chính là hình vuông $$C'ECF$$. Hai hình chữ nhật kích thước $$a \times b$$ là $$B'BCF$$ và $$D'ECD$$ cũng giao nhau tại hình vuông $$C'ECF$$. Do đó phần diện tích còn lại $$(a - b)^2$$ bằng tổng diện tích hình vuông cạnh $$a$$ và hình vuông cạnh $$b$$ trừ đi diện tích hai hình chữ nhật kích thước $$a \times b$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art05-fig02.svg' | relative_url }}" alt="Hình 2 — Minh họa (a-b)^2 = a^2 + b^2 - 2ab">
  <figcaption>Hình 2</figcaption>
</figure>

## 3. $$(a + b)(a - b) = a^2 - b^2$$ ($$a > b$$)

Trên Hình 3, hình chữ nhật $$ABCD$$ có chiều dài $$AB = a + b$$ và chiều rộng $$BC = a - b$$. Vì hai hình chữ nhật $$B'BCB''$$ và $$D'DEF$$ bằng nhau (cùng kích thước $$(a - b) \times b$$) nên diện tích hình chữ nhật $$ABCD$$ bằng diện tích hình chữ L $$AB'B''EFD'$$, tức bằng hiệu diện tích hình vuông cạnh $$a$$ ($$AB'C''D'$$) và hình vuông cạnh $$b$$ ($$EB''C''F$$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art05-fig03.svg' | relative_url }}" alt="Hình 3 — Minh họa (a+b)(a-b) = a^2 - b^2">
  <figcaption>Hình 3</figcaption>
</figure>

## 4. $$(a + b)^3 = a^3 + b^3 + 3a^2b + 3ab^2$$

Thể tích hình lập phương cạnh $$a + b$$ bằng tổng thể tích của:
- một hình lập phương cạnh $$a$$ ($$a^3$$) và một hình lập phương cạnh $$b$$ ($$b^3$$) nằm chéo nhau qua tâm (Hình 4);
- ba hình lăng trụ đứng đáy vuông cạnh $$a$$, chiều cao $$b$$ (tổng thể tích $$3a^2b$$, Hình 5);
- ba hình lăng trụ đứng đáy vuông cạnh $$b$$, chiều cao $$a$$ (tổng thể tích $$3ab^2$$, Hình 6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art05-fig04.svg' | relative_url }}" alt="Hình 4, 5, 6 — Phân tích thể tích hình lập phương cạnh a+b">
  <figcaption>Hình 4, 5, 6</figcaption>
</figure>

## 5. $$(a - b)^3 = a^3 + 3ab^2 - 3a^2b - b^3$$ ($$a > b$$)

Từ hình lập phương $$ABCD.EFGH$$ cạnh $$a$$ (Hình 7), lần lượt cắt đi ba hình lăng trụ đứng đáy vuông cạnh $$a$$, chiều cao $$b$$ (mặt trước, mặt phải và mặt đáy, tổng thể tích $$3a^2b$$).

- Lát cắt thứ hai giao với lát cắt thứ nhất theo một lăng trụ đứng đáy vuông cạnh $$b$$, chiều cao $$a$$ (thể tích $$ab^2$$), nên cần bù lại $$ab^2$$.
- Lát cắt thứ ba giao với hai lát cắt trước theo hai lăng trụ đứng đáy vuông cạnh $$b$$, chiều cao $$a$$, mà hai lăng trụ này lại chồng lên nhau một hình lập phương cạnh $$b$$ (thể tích $$b^3$$), nên cần bù lại $$2ab^2 - b^3$$.

Phần còn lại chính là hình lập phương cạnh $$a - b$$, vậy $$(a - b)^3 = a^3 - 3a^2b + 3ab^2 - b^3$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art05-fig05.svg' | relative_url }}" alt="Hình 7, 8 — Minh họa (a-b)^3 bằng cắt khối lập phương cạnh a">
  <figcaption>Hình 7, 8</figcaption>
</figure>

## 6. Bình phương của một tổng nhiều số hạng

$$(a + b + c + d + e + \cdots)^2 = a^2 + b^2 + c^2 + d^2 + e^2 + \cdots + 2(ab + ac + \cdots + de + \cdots).$$

Chia cạnh hình vuông độ dài $$a + b + c + d + e$$ thành các đoạn tương ứng (Hình 9): các ô trên đường chéo chính là các hình vuông diện tích $$a^2, b^2, c^2, d^2, e^2$$, còn các ô ngoài đường chéo ghép từng cặp đối xứng thành các cặp hình chữ nhật có diện tích $$ab, ac, \ldots, de$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art05-fig06.svg' | relative_url }}" alt="Hình 9 — Lưới hình vuông minh họa bình phương của tổng nhiều số hạng">
  <figcaption>Hình 9</figcaption>
</figure>
