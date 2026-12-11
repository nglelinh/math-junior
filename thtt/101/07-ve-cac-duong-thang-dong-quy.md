---
layout: thtt_article
title: "Về các đường thẳng đồng quy"
slug: "07-ve-cac-duong-thang-dong-quy"
section: "Bạn đọc tìm tòi"
author: "Dương Hùng Sơn"
issue: 101
month: "3–4"
year: 1978
magazine_pages: "14–15"
lang: vi
permalink: /thtt/101/07-ve-cac-duong-thang-dong-quy/
---

Trong hình học không gian chúng ta thường gặp các bài toán về chứng minh nhiều đường thẳng trong một khối hình học nào đó đồng quy.

Chúng ta có thể rút ra nhận xét về các đường thẳng đồng quy như sau:

> *Nhiều đường thẳng cắt nhau đôi một mà không đồng quy thì phải đồng phẳng và không đồng phẳng thì phải đồng quy.* $^{(*)}$

Ta chứng minh mệnh đề $(*)$ bằng quy nạp.

- Cho ba đường thẳng $a, b, c$ cắt nhau đôi một. Vì $a$ và $b$ cắt nhau nên hai đường thẳng này xác định một mặt phẳng. Nếu $c$ không đi qua giao điểm của $a$ và $b$ thì $c$ phải nằm trong mặt phẳng chứa $a, b$, vì nếu không thì $c$ chỉ cắt mặt phẳng đó tại một điểm, không thể cắt cả $a$ và $b$ được. Điều đó có nghĩa là ba đường thẳng $a, b, c$ đôi một cắt nhau thì nếu chúng không đồng quy thì chúng phải đồng phẳng và nếu không đồng phẳng thì phải đồng quy: mệnh đề $(*)$ đúng với ba đường thẳng.

- Giả sử $(*)$ đúng với $k$ đường thẳng, ta chứng minh nó cũng đúng với $k + 1$ đường thẳng.

  Giả thiết cho $k + 1$ đường thẳng đôi một cắt nhau. Chọn $k$ đường thẳng bất kỳ trong $k + 1$ đường. Vì $(*)$ đã đúng với $k$ đường thẳng, nên nếu $k$ đường chọn đó không đồng quy thì chúng phải đồng phẳng. Rõ ràng đường thẳng còn lại muốn cắt cả $k$ đường đã chọn thì cũng phải nằm trong mặt phẳng chứa $k$ đường đó: trong trường hợp này $k + 1$ đường thẳng đồng phẳng. Nếu $k$ đường thẳng đã chọn không đồng phẳng thì chúng phải đồng quy. Đường thẳng còn lại muốn cắt cả $k$ đường thì phải đi qua giao điểm của $k$ đường đó: trong trường hợp này $k + 1$ đường thẳng đồng quy.

Với mệnh đề $(*)$ ta giải được dễ dàng các bài toán sau đây.

## Bài toán 1

**Đề bài.** Chứng minh rằng các đường thẳng nối đỉnh của tứ diện $ABCD$ với trọng tâm của các mặt đối diện thì đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-07-h1.svg' | relative_url }}" alt="Bài toán 1: Tứ diện ABCD với các trọng tâm G1, G2 của mặt BCD và ACD">
  <figcaption>Tứ diện $ABCD$ và các đường nối đỉnh với trọng tâm mặt đối diện</figcaption>
</figure>

*Lời giải.* Trọng tâm của các mặt $BCD, CDA, DAB, ABC$ tương ứng là $G_1, G_2, G_3, G_4$. Gọi $M$ là điểm giữa của $CD$ thì $G_1 \in BM,\; G_2 \in AM$. Vậy $AG_1$ và $BG_2$ cùng nằm trong mặt phẳng $(ABM)$ nên cắt nhau. Tương tự ta chứng minh được rằng tất cả các đường $AG_1, BG_2, CG_3, DG_4$ lần lượt cắt nhau đôi một, mà chúng không đồng phẳng, vậy chúng phải đồng quy.

## Bài toán 2

**Đề bài.** Cho tứ diện $ABCD$ có các cạnh đối diện đôi một vuông góc với nhau. Chứng minh rằng bốn đường cao của nó đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-07-h2.svg' | relative_url }}" alt="Bài toán 2: Tứ diện trực tâm ABCD với các đường cao hA, hB cắt nhau trong mặt phẳng ABE">
  <figcaption>Tứ diện $ABCD$ có các cạnh đối diện đôi một vuông góc</figcaption>
</figure>

*Lời giải.* Gọi $h_A, h_B, h_C, h_D$ là các đường cao hạ từ các đỉnh $A, B, C, D$ tương ứng của tứ diện. Gọi chân các đường cao $h_A, h_B$ tương ứng là $H_1, H_2$. Đường thẳng $BH_1$ cắt $CD$ tại $E$.

Vì $CD$ vuông góc với $AH_1$ và $AB$ nên $CD \perp (ABH_1)$, do đó $CD \perp BE$ và $CD \perp AE$. Mặt khác, $CD$ vuông góc với $BH_2$ và $AB$ nên $CD \perp (ABH_2)$, suy ra $CD \perp AH_2$.

Vậy $A, H_2, E$ thẳng hàng, suy ra $h_A$ và $h_B$ cùng nằm trong mặt phẳng $(ABE)$ nên cắt nhau.

Tương tự ta suy ra các đường cao $h_A, h_B, h_C, h_D$ cắt nhau từng đôi một.

Như vậy $h_A, h_B, h_C, h_D$ cắt nhau đôi một mà chúng không đồng phẳng, vậy chúng phải đồng quy.
