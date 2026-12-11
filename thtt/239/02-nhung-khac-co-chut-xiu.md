---
layout: thtt_article
title: "Nhưng khác có chút xíu"
slug: "02-nhung-khac-co-chut-xiu"
section: "Dành cho các bạn Trung học cơ sở"
author: "Phan Thanh Quang (TP. Hồ Chí Minh)"
issue: 239
month: "05"
year: 1997
magazine_pages: "2, Bìa 4"
pages: "2, Bìa 4"
lang: vi
permalink: /thtt/239/02-nhung-khac-co-chut-xiu/
---

Ta đã biết rằng bằng thước và compas không thể dựng được một đoạn thẳng có độ dài bằng chu vi một đường tròn cho trước.

Bằng thước và compas cũng không thể dựng được một hình vuông có diện tích bằng diện tích một hình tròn cho trước. Nghĩa là bài toán "cầu phương một hình tròn" là một bài toán không có lời giải, đừng có mất thì giờ tìm kiếm vô ích, vì điều khẳng định đó đã được chứng minh chặt chẽ.

Tuy vậy, như để "đỡ nghiện", nhiều người vẫn tìm cách giải các bài toán trên một cách gần đúng, nghĩa là sai số phạm phải rất nhỏ, gần như không đáng kể, nếu bán kính đường tròn khá lớn.

Sau đây là hai bài giải khá độc đáo, chỉ dùng kiến thức toán không quá lớp 9.

### Bài 1

Cho đường tròn tâm $O$ bán kính $R$ và đường kính $AB$. Trên đường thẳng vuông góc với $AB$ tại tâm $O$ lấy điểm $C$ sao cho $OC = AB$. $CA$ và $CB$ lần lượt cắt đường tròn tại $D$ và $E$. Gọi $F$ là trung điểm của $DE$.

So sánh chu vi tam giác $CDF$ với chu vi nửa đường tròn tâm $O$ đã cho.

Nếu $R = 100\text{ m}$ thì hiệu giữa hai chu vi xấp xỉ là bao nhiêu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-02-bai-1-chu-vi-nua-duong-tron.svg' | relative_url }}" alt="Hình vẽ Bài 1 — Tam giác CDF có chu vi xấp xỉ nửa chu vi đường tròn (O, R)">
  <figcaption>Hình vẽ Bài 1</figcaption>
</figure>

**Lời giải.** Áp dụng định lí Pitago vào $\triangle CAO$ ta có $CA = R\sqrt{5}$.

Từ $CD \times CA = CG \times CH$, với $CG = R$, $CH = 3R$, $CA = R\sqrt{5}$ suy ra:
$$CD = \frac{3R}{\sqrt{5}} = 0{,}6R\sqrt{5}.$$

Vì $DF \parallel AO$, áp dụng định lí Ta-lét vào $\triangle CAO$ ta có $CF = 0{,}6 \cdot CO$, $DF = 0{,}6 \cdot AO$, tức là $CF = 1{,}2R$ và $DF = 0{,}6R$.

Chu vi $\triangle CDF$ là:
$$P_{\triangle CDF} = R\left(0{,}6\sqrt{5} + 1{,}2 + 0{,}6\right) \approx 3{,}141640R.$$

Suy ra hiệu giữa chu vi $\triangle CDF$ và chu vi nửa đường tròn $(O)$ xấp xỉ là $0{,}000048R$. Nếu $R = 100\text{ m}$ thì hiệu đó xấp xỉ bằng $4{,}8\text{ mm}$.

Nếu lấy chu vi $\triangle CDF$ thay cho chu vi nửa đường tròn thì sai số phạm phải có $4{,}8\text{ mm}$! Thật là quá thỏa mãn!

### Bài 2

Cho đường tròn tâm $O$, đường kính $AB$. Kẻ tiếp tuyến $Bx$ với đường tròn. Trên đường kính $AB$ lấy điểm $C$ sao cho $AC = \dfrac{5}{6}AO$. Với $C$ làm tâm, kẻ đường tròn bán kính bằng $2AB$. Đường tròn này cắt $Bx$ tại $D$. $AD$ cắt đường tròn $(O)$ tại $E$.

So sánh diện tích của hình tròn $(O)$ và diện tích hình vuông có cạnh là $BE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-02-bai-2-cau-phuong-gan-dung.svg' | relative_url }}" alt="Hình vẽ Bài 2 — Dựng đoạn BE sao cho BE^2 xấp xỉ diện tích hình tròn (O, R)">
  <figcaption>Hình vẽ Bài 2</figcaption>
</figure>

**Lời giải.** Ta có:
$$BD^2 = CD^2 - CB^2 = 16R^2 - \left(\frac{7R}{6}\right)^2 = \frac{527R^2}{36};$$
$$AD^2 = 4R^2 + BD^2 = \frac{671R^2}{36}.$$

Các tam giác đồng dạng $AEB$ và $ABD$ cho ta:
$$\frac{BE}{BD} = \frac{AB}{AD} \Rightarrow BE = 2R \cdot \frac{BD}{AD}.$$

Diện tích hình vuông cạnh $BE$ là:
$$BE^2 = \frac{4R^2 \times 527}{671} \approx 3{,}14158R^2.$$

So với $\pi R^2$ thì giá trị này chỉ khác có $0{,}00001R^2$.

Nếu $R = 100\text{ m}$ thì sai số chỉ là $10\text{ dm}^2$! Bằng diện tích $2{,}5$ viên gạch bông! Tốt quá rồi, không mong gì hơn.

**Lời bàn của tác giả:** Hai bài toán trên có thể gợi cho ta phương pháp tìm lời giải hình học gần đúng với sai số tùy ý? Tác giả cũng chưa biết trả lời sao. Mong các bạn nghĩ giúp.
