---
layout: thtt_article
title: "Giải đáp: Chia hình thành ba phần bằng nhau"
slug: "05-toan-hoc-muon-mau-chia-hinh-thanh-ba-phan-bang-nhau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 324
month: "06"
year: 2004
magazine_pages: "5"
pages: "5"
lang: vi
permalink: /thtt/324/05-toan-hoc-muon-mau-chia-hinh-thanh-ba-phan-bang-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

*(Câu hỏi đăng trong THTT số 320 tháng 2/2004)*

### 1) Cách chia tam giác $ABC$ thành ba phần bằng nhau xuất phát từ điểm $E$ trên $AB$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/thmm-hinh-1-chia-tam-giac.svg' | relative_url }}" alt="Hình 1 — Chia tam giác ABC thành ba phần bằng nhau">
  <figcaption>Hình 1</figcaption>
</figure>

Lấy các điểm $H, K$ trên $AB$ sao cho $AH = HK = KB$. Nối $EC$. Kẻ $HM$ và $KN$ song song (hoặc trùng) với $EC$, cắt đường gấp khúc $ACB$ tại $M$ và $N$. Trên hình 1 ta có:

$$S_{EBN} = S_{KBN} + S_{KEN} = S_{KBN} + S_{KCN} = S_{KBC} = \frac{1}{3} S_{ABC}.$$

Chứng minh tương tự có $S_{EAM} = \dfrac{1}{3} S_{ABC}$, nên $S_{EMCN} = S_{ABC} - (S_{EBN} + S_{EAM}) = \dfrac{1}{3} S_{ABC}$. Vậy $EM, EN$ chia $\triangle ABC$ thành ba phần bằng nhau. Trường hợp $E$ thuộc $AH$ hoặc $BK$ được chứng minh tương tự.

### 2) Cách chia tứ giác $ABCD$ thành ba phần bằng nhau xuất phát từ điểm $E$ trên $AB$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/thmm-hinh-2-chia-tu-giac.svg' | relative_url }}" alt="Hình 2 — Chia tứ giác ABCD thành ba phần bằng nhau">
  <figcaption>Hình 2</figcaption>
</figure>

Từ $A$ kẻ $AF$ song song (hoặc trùng) với $ED$, cắt tia $CD$ ở $F$ (h. 2).

Ta có:

$$S_{ABCD} = S_{EBCD} + S_{EAD} = S_{EBCD} + S_{EFD} = S_{EBCF} \qquad (*)$$

Trên $BF$ lấy các điểm $H, K$ sao cho $FH = HK = KB$. Kẻ $HM$ và $KN$ song song (hoặc trùng) với $EC$. Xảy ra các trường hợp sau:

a) Nếu hai tia $HM$ và $KN$ cắt đường gấp khúc $BCD$ tại $M$ và $N$ thì $EM, EN$ chia $ABCD$ thành ba phần bằng nhau.

b) Nếu tia $KN$ cắt đường gấp khúc $BCD$ tại $N$, tia $HM$ cắt đoạn $FD$ tại $M$ (khác $D$) thì từ $M$ kẻ $MP \parallel ED$, cắt đoạn $AD$ ở $P$. Lúc đó $EN, EP$ chia $ABCD$ thành ba phần bằng nhau.

c) Nếu hai tia $HM$ và $KN$ cắt đoạn $FD$ tại $M$ và $N$ (khác $D$) thì kẻ $MP$ và $NQ$ song song với $ED$ cắt đoạn $AD$ lần lượt tại $P$ và $Q$. Lúc đó $EP, EQ$ chia $ABCD$ thành ba phần bằng nhau.

Dưới đây chứng minh trường hợp (b) ở hình 2, bạn đọc tự chứng minh các trường hợp còn lại:

$$S_{EBCN} = S_{EBC} + S_{ECN} = S_{EBC} + S_{EKC} = S_{EKB} + S_{BKC} = \frac{1}{3} S_{BEF} + \frac{1}{3} S_{BCF} = \frac{1}{3} S_{EBCF} = \frac{1}{3} S_{ABCD} \text{ theo } (*).$$

$$S_{ENDP} = S_{END} + S_{EDP} = S_{END} + S_{EDM} = S_{ENM} = \frac{1}{2} S_{ENF} = \frac{1}{3} S_{ABCD}.$$

$$S_{EAP} = S_{ABCD} - (S_{EBCN} + S_{ENDP}) = \frac{1}{3} S_{ABCD}.$$

Cách chia tam giác và tứ giác như trên có ưu điểm là không phụ thuộc vị trí điểm $E$ trên $AB$ và có thể mở rộng cho trường hợp chia tam giác, tứ giác thành $n$ ($n \ge 2$) phần bằng nhau.

*Nhận xét.* Nhiều bạn chưa xét đủ các trường hợp. Các bạn có lời giải tốt được nhận tặng phẩm là: Nguyễn Văn Linh (THPT chuyên Hà Nam), Nguyễn Văn Ngọc (THPT chuyên Bắc Ninh), Vũ Ngọc Đào (THCS Lê Quý Đôn, Ý Yên, Nam Định).

*Phi Phi*
