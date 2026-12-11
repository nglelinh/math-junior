---
layout: thtt_article
title: "Toán học muôn màu: Phân chia tam giác thành các tam giác — Giải đáp «Bắn bi trên bàn hình vuông»"
slug: "17-toan-hoc-muon-mau-phan-chia-tam-giac"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 322
month: "04"
year: 2004
magazine_pages: "Bìa 3, 24"
pages: "Bìa 3, 24"
lang: vi
permalink: /thtt/322/17-toan-hoc-muon-mau-phan-chia-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

### PHÂN CHIA TAM GIÁC THÀNH CÁC TAM GIÁC

Cho tam giác $ABC$. Kẻ đoạn thẳng $AD_1$ ($D_1$ nằm trong đoạn $BC$) không vuông góc với $BC$ thì trong hai góc $\widehat{AD_1B}$, $\widehat{AD_1C}$ có một góc nhọn một góc tù.

Nếu $\triangle ABC$ có góc $B$ tù thì khi kẻ $n - 1$ đoạn $AD_1, AD_2, \dots, AD_{n-1}$ với $D_1, D_2, \dots, D_{n-1}$ nằm trong $BC$ ta phân chia tam giác $ABC$ thành $n$ tam giác tù (rời nhau) (hình 1 ứng với $n = 3$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/bia3-phan-chia-tam-giac-h1.svg' | relative_url }}" alt="Hình 1: Phân chia tam giác tù ABC thành 3 tam giác tù">
  <figcaption>Hình 1</figcaption>
</figure>

Nếu $\triangle ABC$ có ba góc nhọn hoặc góc $A$ không nhọn, thì ta luôn luôn kẻ được $2n - 1$ đoạn thẳng (đoạn thẳng thứ nhất xuất phát từ $A$) để phân chia được $\triangle ABC$ thành $2n$ tam giác, trong đó có $n$ tam giác nhọn và $n$ tam giác tù (hình 2 ứng với $n = 2$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/bia3-phan-chia-tam-giac-h2.svg' | relative_url }}" alt="Hình 2: Phân chia tam giác ABC thành 2 tam giác nhọn và 2 tam giác tù">
  <figcaption>Hình 2</figcaption>
</figure>

**Dành cho bạn đọc:** Bạn có thể phân chia một tam giác $ABC$ với góc $A$ tù thành ít nhất bao nhiêu tam giác nhọn? Hãy giải thích vì sao không thể ít hơn thế.

### Giải đáp: BẮN BI TRÊN BÀN HÌNH VUÔNG *(THTT số 319, tháng 1/2004)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/bia3-ban-bi-h3.svg' | relative_url }}" alt="Hình 3: Bàn hình vuông 5x5 ô vuông và các đường chéo đường đi của viên bi">
  <figcaption>Hình 3</figcaption>
</figure>

**Nhận xét.**
1. Viên bi phải đi từ $A$ đến $C$ qua đường chéo của tất cả $9$ ô vuông.
2. Đường đi dài nhất (không gặp vật chắn nào) của một viên bi là các hình chữ nhật $M_i N_i P_i Q_i$ ($i = 1, 2, 3, 4$) (các hình chữ nhật mà viên bi đi qua phải giao với $AC$ chỉ tại các đỉnh ô vuông thuộc $AC$).

Mỗi hình chữ nhật đó đi qua các đường chéo của $18$ ô vuông. Nếu kể cả $AC$ thì chỉ cần đặt $4$ tấm chắn thuộc $AC$ và cạnh của $4$ hình chữ nhật trên thì nó sẽ đi qua đường chéo của $18 \cdot 4 + 9 = 81$ ô vuông.

**Cách đặt vật chắn:** Có nhiều cách đặt $4$ vật chắn (nằm ngang hoặc nằm dọc) sao cho:
1. Có ít nhất $1$ vật chắn nằm ở đỉnh ô vuông bên trong $AC$.
2. Mỗi cặp hình chữ nhật $M_i N_i P_i Q_i$ ($i = 1, 2, 3, 4$) phải giao nhau ở $1$ vật chắn để viên bi phải di chuyển từ hình chữ nhật này qua hình chữ nhật kia.

*Các bạn sau có lời giải tốt hơn cả được nhận tặng phẩm:*
1. Nguyễn Anh Việt, 12A3, THPT chuyên Vĩnh Phúc
2. Nguyễn Duy Cừ, 11A1, THPT Ngô Gia Tự, Lập Thạch, Vĩnh Phúc
3. Nguyễn Kim Dũng, 12C, THPT Tam Nông, Phú Thọ
4. Bùi Phi Anh, 11 Lý, THPT Hà Nội – Amsterdam, Hà Nội
5. Phạm Tiến Vương, 11B11, THPT Bình Sơn, Quảng Ngãi
6. Hoàng Văn Tuyến, 9A, THCS Lê Văn Thịnh, Gia Bình, Bắc Ninh

*PHI PHI*
