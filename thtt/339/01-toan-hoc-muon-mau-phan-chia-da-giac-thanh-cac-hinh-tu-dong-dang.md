---
layout: thtt_article
title: "Phân chia đa giác thành các hình tự đồng dạng & Giải đáp: Cắt các hình vuông ghép thành đa giác đều"
slug: "01-toan-hoc-muon-mau-phan-chia-da-giac-thanh-cac-hinh-tu-dong-dang"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 339
month: "09"
year: 2005
magazine_pages: "Bìa 2 & tr. 31"
pages: "Bìa 2 & tr. 31"
lang: vi
permalink: /thtt/339/01-toan-hoc-muon-mau-phan-chia-da-giac-thanh-cac-hinh-tu-dong-dang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Phân chia đa giác thành các hình tự đồng dạng

Một tấm bìa hình bình hành (hoặc hình chữ nhật, hình thoi, hình vuông), có thể cắt ra thành 4 mảnh bằng nhau và đồng dạng với hình bình hành ban đầu như ở hình 1.

Nói cách khác, có thể ghép 4 mảnh bìa hình bình hành bằng nhau thành một hình bình hành đồng dạng với hình ban đầu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/thmm-hinh-1-hinh-binh-hanh.svg' | relative_url }}" alt="Hình 1 — Cắt hình bình hành thành 4 mảnh bằng nhau và đồng dạng với hình ban đầu">
  <figcaption>Hình 1</figcaption>
</figure>

Hiển nhiên nếu tiếp tục cắt $n$ lần như trên ta được $4^n$ hình bằng nhau và đều đồng dạng với hình ban đầu nên chỉ cần xét với số mũ $n = 1$.

### Dành cho bạn đọc

1. Các tấm bìa hình đa giác đều nào có tính chất như trên?
2. Các tấm bìa hình đa giác (lồi, lõm) không đều nào có tính chất như trên?

## Giải đáp: Cắt các hình vuông ghép thành đa giác đều

*(Đề đăng trên THTT số 336 tháng 6/2005)*

1. Xét đa giác đều $n$ cạnh nội tiếp đường tròn tâm $O$ bán kính $R$. Đa giác này gồm $n$ tam giác cân và bằng nhau có đỉnh là $O$, cạnh bên là $R$ và góc ở đỉnh là $\dfrac{360^\circ}{n}$, do đó diện tích đa giác đều $n$ cạnh là

$$S_n = \frac{n}{2} R^2 \sin\frac{360^\circ}{n}.$$

Từ đó $S_n = k \cdot R^2$ với $k$ là số nguyên $\Leftrightarrow k = \dfrac{n}{2}\sin\dfrac{360^\circ}{n}$ là số nguyên.

Dễ thấy với $n = 4$ thì $S_4 = 2R^2$, với $n = 12$ thì $S_{12} = 6R^2\sin 30^\circ = 3R^2$.

Việc chứng minh $S_n = kR^2$ với $k$ nguyên dẫn đến giải phương trình bậc $n$ hệ số nguyên nghiệm hữu tỉ, phương trình này có nghiệm là $n = 4$ và $n = 12$ (tương ứng $k = 2$ và $k = 3$; nguyên bản in $k = 4$ và $k = 12$).

2. Dưới đây trình bày 3 cách cắt ba hình vuông thành 9 mảnh rồi ghép lại thành hình đa giác đều 12 cạnh. Ta xếp 3 hình vuông sát nhau sao cho có 1 đỉnh chung cho cả 3 hình vuông. Các mảnh bị cắt rời ra ở ba hình vuông rồi xếp vào góc vuông còn lại được in đậm hơn trên các hình 2, 3, 4.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/thmm-hinh-2-cat-ghep-da-giac-deu.svg' | relative_url }}" alt="Hình 2 — Cách cắt ghép thứ nhất từ ba hình vuông thành đa giác đều 12 cạnh">
  <figcaption>Hình 2</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/thmm-hinh-3-cat-ghep-da-giac-deu.svg' | relative_url }}" alt="Hình 3 — Cách cắt ghép thứ hai từ ba hình vuông thành đa giác đều 12 cạnh">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/thmm-hinh-4-cat-ghep-da-giac-deu.svg' | relative_url }}" alt="Hình 4 — Cách cắt ghép thứ ba từ ba hình vuông thành đa giác đều 12 cạnh">
  <figcaption>Hình 4</figcaption>
</figure>

**Các bạn có lời giải tốt, được nhận tặng phẩm:** Nguyễn Văn Ngọc (11 Lý, THPT chuyên Bắc Ninh), Nguyễn Thị Thanh Thủy (Lê Chân, Hải Phòng), Trần Khắc Dũng (11B, THPT Anh Sơn 1, Nghệ An), Tô Phương Nhung (12A2, THPT Mai Sơn, Sơn La), Lê Như Mạnh (Thọ Xuân, Thanh Hóa).

*PHI PHI*
