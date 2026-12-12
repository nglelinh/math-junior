---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 57/75)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-75"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu"
issue: 546
month: 12
year: 2022
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/546/du-lich-the-gioi-qua-cac-bai-toan-hay-75/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán kỳ trước

**Bài toán 57 (Japan MO 2002).** Chứng minh rằng với mọi $a, b, c$ không âm (không đồng thời bằng $0$) ta có bất đẳng thức
$$\dfrac{(b + c - a)^2}{(b + c)^2 + a^2} + \dfrac{(c + a - b)^2}{(c + a)^2 + b^2} + \dfrac{(a + b - c)^2}{(a + b)^2 + c^2} \ge \dfrac{3}{5} \quad (1).$$

### Lời giải

**Cách 1** *(của bạn Nguyễn Hùng Cường, xã Nhơn Mỹ, TX. An Nhơn, Bình Định)*. Đặt vế trái của $(1)$ là $F(a, b, c)$. Do $F(a, b, c) = F(ta, tb, tc)$ với mọi $t > 0$ nên không mất tính tổng quát ta chuẩn hóa $a + b + c = 3$. Khi đó $(1)$ trở thành:
$$\dfrac{(3 - 2a)^2}{(3 - a)^2 + a^2} + \dfrac{(3 - 2b)^2}{(3 - b)^2 + b^2} + \dfrac{(3 - 2c)^2}{(3 - c)^2 + c^2} \ge \dfrac{3}{5} \quad (2).$$

Ta chứng minh:
$$\dfrac{(3 - 2a)^2}{(3 - a)^2 + a^2} \ge -\dfrac{18}{25}a + \dfrac{23}{25}, \quad \forall a \ge 0 \quad (3).$$
Thật vậy:
$$(3) \iff 9 - 12a + 4a^2 \ge \left(-\dfrac{18}{25}a + \dfrac{23}{25}\right)(9 - 6a + 2a^2) \iff \dfrac{36}{25}a^3 - \dfrac{54}{25}a^2 + \dfrac{18}{25} \ge 0 \iff \dfrac{1}{25}(a - 1)^2(36a + 18) \ge 0 \quad (4).$$
Bất đẳng thức $(4)$ luôn đúng với mọi $a \ge 0$, nên $(3)$ được chứng minh. Tương tự đối với $b$ và $c$. Cộng theo vế ba bất đẳng thức ta được:
$$\text{VT}(2) \ge -\dfrac{18}{25}(a + b + c) + \dfrac{69}{25} = -\dfrac{18}{25}\cdot 3 + \dfrac{69}{25} = \dfrac{3}{5}.$$
Đẳng thức xảy ra khi $a = b = c = 1$.

**Cách 2** *(của bạn Trương Quang An, xã Nghĩa Thắng, H. Tư Nghĩa, Quảng Ngãi)*. Ta có:
$$(1) \iff \dfrac{(b + c)a}{(b + c)^2 + a^2} + \dfrac{(c + a)b}{(c + a)^2 + b^2} + \dfrac{(a + b)c}{(a + b)^2 + c^2} \le \dfrac{6}{5}.$$

Ta có $a^2 + (b + c)^2 = \left(a^2 + \dfrac{(b + c)^2}{4}\right) + \dfrac{3(b + c)^2}{4} \ge a(b + c) + \dfrac{3(b + c)^2}{4} = \dfrac{(b + c)(4a + 3b + 3c)}{4}$, suy ra
$$\dfrac{(b + c)a}{(b + c)^2 + a^2} \le \dfrac{4a}{4a + 3b + 3c} \quad (*).$$

Với $a = 0$ thì $(*)$ luôn đúng. Với $a > 0$, theo bất đẳng thức Schwarz có:
$$\dfrac{1}{25}\left(\dfrac{9^2 a}{3(a + b + c)} + \dfrac{a}{a}\right) \ge \dfrac{4a}{4a + 3b + 3c} \implies \dfrac{(b + c)a}{(b + c)^2 + a^2} \le \dfrac{27a}{25(a + b + c)} + \dfrac{1}{25}.$$
Tương tự với $b$ và $c$. Cộng theo vế ba bất đẳng thức ta được:
$$\dfrac{(b + c)a}{(b + c)^2 + a^2} + \dfrac{(c + a)b}{(c + a)^2 + b^2} + \dfrac{(a + b)c}{(a + b)^2 + c^2} \le \dfrac{27(a + b + c)}{25(a + b + c)} + \dfrac{3}{25} = \dfrac{6}{5}.$$
Vậy bất đẳng thức $(1)$ được chứng minh.

*Nhận xét.* Ngoài hai bạn Cường, An, bạn Trần Thị Thanh Thư (Thừa Thiên Huế) và bạn Đào Văn Nam (Hà Nội) cũng có lời giải đúng. — *Như Hoàng*

## Bài tập đề nghị

**Bài toán 75** *(hạn gửi lời giải về Tòa soạn TH&TT trước ngày 31/1/2023)*. Trong mặt phẳng của tam giác bất kỳ $ABC$ và về phía ngoài tam giác ấy người ta dựng các tam giác $BCP, CAQ, ABR$ sao cho $\widehat{PBC} = \widehat{CAQ} = 45^\circ$, $\widehat{BCP} = \widehat{QCA} = 30^\circ$, $\widehat{ABR} = \widehat{BAR} = 15^\circ$. Chứng minh rằng $\widehat{QRP} = 90^\circ$ và $QR = RP$.

*Khánh Hữu (Hà Nội)*
