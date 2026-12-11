---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 89 (Romania 1999) & Đề bài toán 91"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-89"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu (Hà Nội)"
issue: 560
month: 2
year: 2024
magazine_pages: "46"
lang: vi
permalink: /thtt/560/11-du-lich-the-gioi-qua-cac-bai-toan-hay-89/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Bài toán 89 *(Thi chọn đội tuyển IMO của Romania, 1999)*

*Cho $O, A, B, C$ là các điểm di động trong mặt phẳng sao cho $OA = 4$, $OB = 2\sqrt{3}$, $OC = \sqrt{22}$. Tìm diện tích lớn nhất có thể có của tam giác $ABC$.*

**Lời giải.** Trước tiên xét tứ diện $MNPQ$ thỏa mãn các tính chất sau:
a) Nếu $H$ là chân đường vuông góc kẻ từ $M$ xuống mặt phẳng $(NPQ)$ thì ta có $HN = 4$, $HP = 2\sqrt{3}$, $HQ = \sqrt{22}$.
b) Các đường thẳng $MN, MP, MQ$ vuông góc với nhau từng đôi một.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-11-b89.svg' | relative_url }}" alt="Hình vẽ Bài toán 89 — Tứ diện MNPQ vuông góc từng đôi một tại M">
  <figcaption>Hình vẽ Bài toán 89</figcaption>
</figure>

Nếu tứ diện như trên tồn tại thì ta lấy điểm $O$ trùng với điểm $H$, rồi vẽ tam giác $ABC$ tùy ý thỏa mãn giả thiết trong mặt phẳng $(NPQ)$. Khi đó ta có:
$$MA = \sqrt{MO^2 + OA^2} = \sqrt{MH^2 + HN^2} = MN.$$
Tương tự: $MB = MP$, $MC = MQ$. Suy ra:
$$V_{ABCM} \le \frac{1}{3}S_{ABM} \cdot MC \le \frac{1}{3} \cdot \frac{1}{2} MA \cdot MB \cdot MC = \frac{1}{3} \cdot \frac{1}{2} MN \cdot MP \cdot MQ = V_{MNPQ}.$$
Vậy $\triangle ABC$ có diện tích lớn nhất bằng diện tích $\triangle NPQ$. Vấn đề còn lại là xác định tứ diện $MNPQ$.

Đặt $x = MH$, ta có $MN = \sqrt{x^2 + 16}$, $MP = \sqrt{x^2 + 12}$, $MQ = \sqrt{x^2 + 22}$.

Gọi $R$ là giao điểm của $NH$ và $PQ$. Hai tam giác vuông $MHN$ và $RMN$ đồng dạng với nhau, do đó:
$$\frac{MR}{MH} = \frac{MN}{NH} \Rightarrow MR = \frac{x\sqrt{x^2 + 16}}{4}.$$
Dễ thấy $MR \perp PQ$, do đó $MR \cdot PQ = MP \cdot MQ$, hay:
$$\sqrt{\frac{x^2(x^2 + 16)}{16}}\sqrt{x^2 + 12 + x^2 + 22} = \sqrt{x^2 + 12}\sqrt{x^2 + 22} \quad (1).$$
Đặt $4y = x^2 + 16$, bình phương hai vế ta được:
$$(y^2 - 4y)(8y + 2) = (4y - 4)(4y + 6) \Leftrightarrow (y - 6)(4y^2 + y - 2) = 0 \quad (2).$$
Vì $y = \dfrac{1}{4}(x^2 + 16) > 4$ nên $(2)$ có nghiệm duy nhất là $y = 6$, suy ra $x = \sqrt{8}$. Từ đó chọn $MN = \sqrt{24}$, $MP = \sqrt{20}$, $MQ = \sqrt{30}$ thì ta được tứ diện $MNPQ$ thỏa mãn yêu cầu. Lúc đó:
$$V_{MNPQ} = \frac{1}{3}MH \cdot S_{NPQ} = \frac{1}{6}MN \cdot MP \cdot MQ.$$
Từ đẳng thức này ta tìm được diện tích lớn nhất của tam giác $ABC$ là:
$$\max S_{ABC} = S_{NPQ} = \frac{MN \cdot MP \cdot MQ}{2MH} = 15\sqrt{2}.$$

*Nhận xét.* Rất tiếc là không có bạn nào tham gia giải bài này.
— *Như Hoàng*

---

### Bài tập đề nghị — Bài toán 91

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/3/2024.*

**Bài toán 91.** *Tìm bộ ba các số hữu tỷ $(a, b, c)$ sao cho*
$$\sqrt[3]{\sqrt[3]{2} - 1} = \sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c}.$$
— *Khánh Hữu (Hà Nội)*
