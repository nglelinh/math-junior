---
layout: thtt_article
title: "Phân chia tam giác đều, ghép thành hình vuông & Giải đáp số 373"
slug: "13-toan-hoc-muon-mau-phan-chia-tam-giac-deu"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 377
month: "11"
year: 2008
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/377/13-toan-hoc-muon-mau-phan-chia-tam-giac-deu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/photos/banner-thmm.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Phân chia tam giác đều, ghép thành hình vuông

Bạn Toán muốn phân chia một tam giác đều thành bốn đa giác rồi ghép chúng lại (không hở, không chờm lên nhau).

Bạn Toán làm như sau. Trên cạnh $AB$ của tam giác đều $ABC$ lấy trung điểm $M$ và trên cạnh $AC$ lấy trung điểm $N$, rồi dựng tam giác $MNP$ vuông cân tại $P$, tia $MP$ và tia $NP$ cắt $BC$ tương ứng tại $D$ và $E$ (h. 1). Cắt tam giác $ABC$ theo các đường thẳng $MD$ và $NE$. Đặt tứ giác $MBEP$ vào vị trí $MAE_1P_1$, đặt tứ giác $NCDP$ vào vị trí $NAD_1P_2$ và đặt tam giác $EDP$ vào vị trí $E_1D_1P_3$, bạn Toán cho rằng đã ghép được hình vuông $PP_1P_3P_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-13-h1.svg' | relative_url }}" alt="Hình 1 — Phân chia tam giác đều ghép thành hình vuông">
  <figcaption>Hình 1</figcaption>
</figure>

**Dành cho bạn đọc:**
1. Hãy chỉ ra rằng cách phân chia và ghép hình của bạn Toán là chưa chuẩn xác.
2. Có thể điều chỉnh cách phân chia trên như thế nào để đạt được kết quả mong muốn?

## Giải đáp: Phân chia tứ giác thành bốn tứ giác có diện tích bằng nhau

*(Đề đăng trên THTT số 373 tháng 7.2008)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-13-h2.svg' | relative_url }}" alt="Hình 2 — Giải đáp phân chia tứ giác">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $G$ là trung điểm của $AC$ và $F$ là trung điểm của $BD$ (h. 2).

- Dễ thấy
$$S_{GMAQ} = S_{GMA} + S_{GAQ} = \frac{1}{4}S_{ABC} + \frac{1}{4}S_{ACD} = \frac{1}{4}S_{ABCD}.$$

Qua điểm $G$ kẻ đường thẳng $x \parallel BD$ (hoặc $x$ trùng $BD$ khi $G$ thuộc $BD$) thì với điểm $X$ bất kì thuộc $x$ ta có
$$S_{XMQ} = S_{GMQ} \implies S_{XMAQ} = S_{GMAQ} = \frac{1}{4}S_{ABCD}.$$
Tương tự có
$$S_{XNCP} = \frac{1}{4}S_{ABCD} = S_{XMAQ}. \qquad (1)$$

- Lập luận như trên qua điểm $F$ kẻ đường thẳng $y \parallel AC$ (hoặc $y$ trùng $AC$ khi $F$ thuộc $AC$) thì với điểm $Y$ bất kì trên $y$ ta có
$$S_{YMBN} = \frac{1}{4}S_{ABCD} = S_{YPDQ}. \qquad (2)$$

- Gọi $K$ là giao điểm của hai đường thẳng $x$ và $y$ (hay $K$ là điểm đối xứng của điểm $E$ qua trung điểm của $GF$) thì từ $(1)$ và $(2)$ có
$$S_{KMAQ} = S_{KNCP} = S_{KMBN} = S_{KPDQ} = \frac{1}{4}S_{ABCD}.$$

Vậy $K$ là điểm cần tìm.

- Trong trường hợp giao điểm $E$ của $AC$ và $BD$ là trung điểm của $AC$ thì điểm $K$ cần tìm trùng với trung điểm $F$ của $BD$.

**Các bạn sau có lời giải tốt, được nhận tặng phẩm:**
1. *Nguyễn Thu Thủy*, 12 Toán, THPT Nguyễn Tất Thành, Yên Bái.
2. *Lê Hữu Nguyên*, 10B1, THPT Yên Định II, Yên Định, Thanh Hóa.
3. *Phan Phú Nguyên*, 8B, THCS Lý Nhật Quang, Đô Lương, Nghệ An.
4. *Lê Thị Phương Thanh*, 8A4, THCS Trần Đăng Ninh, TP. Nam Định.
5. *Trần Xuân Thắm*, 11A1, THPT Phương Xá, Cẩm Khê, Phú Thọ.
