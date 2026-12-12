---
layout: thtt_article
title: "Sai lầm ở đâu?: Kết quả bài «Nửa tin nửa ngờ...» — Phương trình có nghiệm duy nhất ư?"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển & Cao Xuân Nam"
issue: 336
month: "06"
year: 2005
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/336/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Kết quả bài: NỬA TIN NỬA NGỜ...

*(Tạp chí THTT số 330, tháng 12 năm 2004)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/sai-lam-hinh-chop.svg' | relative_url }}" alt="Hình chóp S.ABCD bài Nửa tin nửa ngờ">
</figure>

Rất đông các bạn đã nhận xét đúng là lời giải bài toán đã nêu trong số báo 330 có hai "hạt sạn":

**"Hạt sạn" thứ nhất.** Trong câu a) việc lập luận $AI \perp HI, AK \perp KI \Rightarrow A, H, I, K$ cùng nằm trên một đường tròn là chưa chặt chẽ. Rõ ràng chúng ta cần phải bổ sung thêm việc chứng minh $A, H, I, K$ đồng phẳng. Thật vậy, vì $AH \perp \text{mp}(SBC)$ nên $AH \perp SC$, mà $SC \perp AI$, suy ra $SC \perp \text{mp}(AIH)$. Tương tự $SC \perp \text{mp}(AKI)$. Từ đó bốn điểm $A, H, I, K$ cùng nằm trên mặt phẳng qua $A$ vuông góc với $SC$ tại $I$.

**"Hạt sạn" thứ hai.** Ở câu b) chúng ta dễ nhận ra hệ thức
$$\frac{V_{SAHIK}}{V_{SABCD}} = \left(\frac{SA}{SA}\right)\left(\frac{SH}{SB}\right)\left(\frac{SI}{SC}\right)\left(\frac{SK}{SD}\right)$$
không đúng! (Bạn đó đã vận dụng sai công thức về tỉ số thể tích cho góc tứ diện) dẫn đến kết quả cuối cùng sai. Ta sửa lại lời giải câu b) như sau:
$$\frac{V_{SAHI}}{V_{SABC}} = \left(\frac{SA}{SA}\right)\left(\frac{SH}{SB}\right)\left(\frac{SI}{SC}\right) = \frac{1}{6} \Rightarrow \frac{2V_{SAHI}}{V_{SABCD}} = \frac{1}{6} \tag{1}$$
$$\frac{V_{SAKI}}{V_{SADC}} = \left(\frac{SA}{SA}\right)\left(\frac{SK}{SD}\right)\left(\frac{SI}{SC}\right) = \frac{1}{6} \Rightarrow \frac{2V_{SAKI}}{V_{SABCD}} = \frac{1}{6}. \tag{2}$$
Từ (1), (2) có $\dfrac{V_{SAHIK}}{V_{SABCD}} = \dfrac{1}{6}$, suy ra $\dfrac{V_{AHIKDCB}}{V_{SAHIK}} = 5$.

Năm bạn được nhận quà tặng của Tòa soạn: *Trịnh Quốc Bảo* (Hải Dương), *Nguyễn Thị Thu Thủy* (ĐHSP Hà Nội), *Hoàng Long* (Thanh Hóa), *Dương Minh Tiến* (Vĩnh Long), *Nguyễn Xuân Đạt* (TP Hồ Chí Minh). — **NGỌC HIỂN**

---

## PHƯƠNG TRÌNH CÓ NGHIỆM DUY NHẤT Ư?

Trong một cuốn sách luyện thi Đại học – Cao đẳng có bài toán:

> *Tìm $m$ để phương trình (PT)*
> $$x^2 + (x + 1)^2 = \frac{m}{x^2 + x + 1}$$
> *có nghiệm duy nhất.*

Lời giải trong cuốn sách đó như sau:
Miền xác định là $\mathbb{R}$. PT đã cho có dạng:
$$[2(x^2 + x + 1) - 1](x^2 + x + 1) = m. \tag{1}$$
Đặt $t = x^2 + x + 1 = \left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4} \ge \dfrac{3}{4}$.
PT (1) trở thành $2t^2 - t = m \quad (2)$ ($t \ge \dfrac{3}{4}$) $\Rightarrow$ PT ban đầu có nghiệm duy nhất khi PT (2) có nghiệm duy nhất với $t \ge \dfrac{3}{4}$. Đặt $y = 2t^2 - t$ thì $y' = 4t - 1$, $y' = 0 \Leftrightarrow t = 1/4$.

Lập bảng biến thiên:

| $t$ | $-\infty$ | $1/4$ | $3/4$ | $+\infty$ |
|---|---|---|---|---|
| $y'$ | $-$ | $0$ | $+$ | $+$ |
| $y$ | | | $3/8 \nearrow$ | $+\infty$ |

Từ bảng biến thiên trên, để PT đã cho có nghiệm duy nhất thì $m \ge 3/8$. Nhưng khi tôi thử $m = 1$ vào PT đã cho thì thấy PT đó không có nghiệm duy nhất! Bạn có thể giải thích tại sao lại như thế không? Lời giải của bạn như thế nào?

**CAO XUÂN NAM** *(GV THPT chuyên Hà Giang, Hà Giang)*
