---
layout: thtt_article
title: "Về bài toán quy hoạch tuyến tính trong đại số lớp 10"
slug: "07-ve-bai-toan-quy-hoach-tuyen-tinh-trong-dai-so-10"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Đình Nguyên (Đà Nẵng)"
issue: 242
month: "08"
year: 1997
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/242/07-ve-bai-toan-quy-hoach-tuyen-tinh-trong-dai-so-10/
---

Trong hai cuốn sách *Đại số 10* của NXBGD 1990 có đề cập đến bài toán "Quy hoạch tuyến tính" (Ngô Thúc Lanh, tr. 118; Trần Văn Hạo, tr. 64). Trong cả hai cuốn đều chỉ ra thuật toán để tìm lời giải tối ưu mà không có phần lý giải.

Mục đích của bài báo này là nêu ra một cách lý giải ngắn, gọn dễ hiểu đối với đại đa số học sinh. Chúng ta bắt đầu.

## 1. Đường tựa

**Định nghĩa.** Cho $Q$ là một đa giác lồi, đường thẳng $l$ được gọi là *đường tựa* nếu nó chứa ít nhất một điểm biên của đa giác này mà không chứa một điểm trong nào của đa giác ấy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-07-quy-hoach-12.svg' | relative_url }}" alt="Hình 1 và Hình 2 — Đường tựa l của đa giác lồi Q">
  <figcaption>Hình 1 và Hình 2: Giao $l \cap Q$ là một đỉnh hoặc một cạnh của đa giác $Q$</figcaption>
</figure>

Giao $l \cap Q$ hoặc là một đỉnh hoặc là một cạnh của đa giác $Q$. Trong mọi trường hợp, $Q$ chứa trong một nửa mặt phẳng có bờ là $l$.

**Định lí 1.** Gọi $Q$ là một đa giác lồi, $\vec{n}$ là một vectơ khác $\vec{0}$. Khi đó tồn tại một và chỉ một đường tựa $l$ của $Q$ có tính chất là: nửa mặt phẳng bờ $l$ chứa $Q$ có $\vec{n}$ là pháp vectơ hướng ra ngoài.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-07-quy-hoach-3.svg' | relative_url }}" alt="Hình 3 — Hình chiếu đa giác lồi Q lên đường thẳng m và hai đường tựa l1, l2">
  <figcaption>Hình 3</figcaption>
</figure>

**Chứng minh.** Gọi $m$ là đường thẳng có $\vec{n}$ là vectơ chỉ phương. Chiếu đa giác $Q$ lên $m$, thì hình chiếu là một đoạn thẳng. Các đường thẳng $l_1, l_2$ vuông góc với $m$ và đi qua hai đầu mút của đoạn này là đường tựa của đa giác $Q$, và mỗi đường thẳng ấy có $\vec{n}$ là pháp vectơ. Có một trong hai đường thẳng ấy mà nửa mặt phẳng chứa $Q$ có $\vec{n}$ là pháp vectơ hướng ra ngoài. Đpcm.

## 2. Cực trị hàm tuyến tính trên đa giác lồi

**Định lí 2.** Cho đa giác lồi $Q$. Một hàm tuyến tính $f(M) = Ax + By$ xác định trên $Q$, đạt giá trị lớn nhất (nhỏ nhất) hoặc tại một đỉnh, hoặc trên một cạnh của $Q$, tức là, tồn tại một đỉnh của $Q$ tại đó hàm $f(M)$ đạt giá trị lớn nhất (nhỏ nhất).

**Chứng minh.** Xét vectơ $\vec{n} = (A, B)$. Theo Định lí 1, tồn tại một đường tựa $l$ của đa giác $Q$, để nửa mặt phẳng $P$ có bờ $l$ chứa $Q$, và có $\vec{n}$ là pháp vectơ hướng ra ngoài.

Gọi $M_0(x_0, y_0)$ là điểm chung của $Q$ và $l$. Vì $\vec{n}$ là pháp vectơ hướng ra ngoài của nửa mặt phẳng $P$, nên:
$$\forall M(x, y) \in P: \quad \vec{n} \cdot \overrightarrow{M_0 M} \le 0 \Leftrightarrow (A, B)(x - x_0, y - y_0) \le 0$$
$$\Leftrightarrow A(x - x_0) + B(y - y_0) \le 0 \Leftrightarrow f(M) = Ax + By \le Ax_0 + By_0 = f(M_0).$$
Tức là $f(M)$ đạt giá trị lớn nhất tại $M_0$.

Sau cùng để ý rằng $Q \cap l$ hoặc là một đỉnh hoặc là một cạnh của $Q$ thì suy ra đpcm. Lập luận tương tự cho trường hợp nhỏ nhất.

Như vậy ta đã lý giải được thuật toán đã trình bày trong hai cuốn sách đã nêu.
