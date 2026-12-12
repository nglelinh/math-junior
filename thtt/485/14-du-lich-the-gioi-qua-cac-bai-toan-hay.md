---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 9, Bài 10 & Bài tập đề nghị)"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Ngô Văn Thái & Vũ Đình Hòa"
issue: 485
month: "11"
year: 2017
magazine_pages: "45–46"
pages: [47, 48]
lang: vi
permalink: /thtt/485/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải các bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 483, T9.2017.

### Bài 9 (IMO 1961)
*Gọi $a, b, c$ là độ dài ba cạnh của một tam giác có diện tích là $S$. Chứng minh rằng:*
$$a^2 + b^2 + c^2 \ge 4\sqrt{3}S.$$

**Lời giải.** Vì $a, b, c$ là độ dài ba cạnh của một tam giác nên $a + b - c > 0$; $b + c - a > 0$; $c + a - b > 0$ và
$$a + b + c = (a + b - c) + (b + c - a) + (c + a - b).$$

Theo BĐT Cauchy ta có:
$$a + b + c \ge 3\sqrt[3]{(a + b - c)(b + c - a)(c + a - b)} \quad (*)$$
$$\Leftrightarrow (a + b + c)\sqrt[3]{a + b + c} \ge 3\sqrt[3]{(a + b + c)(a + b - c)(b + c - a)(c + a - b)}$$
$$\Leftrightarrow \sqrt[3]{(a + b + c)^4} \ge 3\sqrt[3]{16 \cdot \left(\frac{a + b + c}{2}\right)\left(\frac{a + b - c}{2}\right)\left(\frac{b + c - a}{2}\right)\left(\frac{c + a - b}{2}\right)}.$$

Áp dụng công thức Heron ta được:
$$\sqrt[3]{(a + b + c)^4} \ge 3\sqrt[3]{16 S^2} \Leftrightarrow (a + b + c)^2 \ge 3\sqrt{3} \cdot 4S.$$

Mặt khác theo bất đẳng thức quen thuộc $3(a^2 + b^2 + c^2) \ge (a + b + c)^2$, suy ra
$$3(a^2 + b^2 + c^2) \ge 3\sqrt{3} \cdot 4S \Leftrightarrow a^2 + b^2 + c^2 \ge 4\sqrt{3}S.$$

Từ BĐT $(*)$, dấu đẳng thức của bài toán xảy ra khi và chỉ khi $a + b - c = b + c - a = c + a - b \Leftrightarrow a = b = c$, khi đó tam giác đã cho là tam giác đều. Bài toán được chứng minh.

*Nhận xét.* Thông qua lời giải này có thể làm chặt hơn bài toán đã cho như sau:
$$a^2 + b^2 + c^2 \ge \frac{1}{3}(a + b + c)^2 \ge 4\sqrt{3}S.$$

### Bài 10 (IMO 2001)
*Cho $x, y, z$ là ba số thực dương. Chứng minh rằng:*
$$\frac{x}{\sqrt{x^2 + 8yz}} + \frac{y}{\sqrt{y^2 + 8zx}} + \frac{z}{\sqrt{z^2 + 8xy}} \ge 1.$$

**Lời giải.** Đặt $x = a^3, y = b^3, z = c^3$, BĐT cần chứng minh tương đương với
$$\sqrt{\frac{a^6}{a^6 + (2bc)^3}} + \sqrt{\frac{b^6}{b^6 + (2ca)^3}} + \sqrt{\frac{c^6}{c^6 + (2ab)^3}} \ge 1$$
$$\Leftrightarrow \frac{1}{\sqrt{1 + \left(\dfrac{2bc}{a^2}\right)^3}} + \frac{1}{\sqrt{1 + \left(\dfrac{2ca}{b^2}\right)^3}} + \frac{1}{\sqrt{1 + \left(\dfrac{2ab}{c^2}\right)^3}} \ge 1.$$

Theo BĐT Cauchy ta có:
$$\sqrt{1 + \left(\frac{2bc}{a^2}\right)^3} = \sqrt{\left(1 + \frac{2bc}{a^2}\right)\left(1 - \frac{2bc}{a^2} + \frac{4b^2 c^2}{a^4}\right)}$$
$$\le \frac{1}{2}\left[\left(1 + \frac{2bc}{a^2}\right) + \left(1 - \frac{2bc}{a^2} + \frac{4b^2 c^2}{a^4}\right)\right] = 1 + \frac{2b^2 c^2}{a^4} \le 1 + \frac{b^4 + c^4}{a^4} = \frac{a^4 + b^4 + c^4}{a^4}$$
$$\Rightarrow \frac{1}{\sqrt{1 + \left(\dfrac{2bc}{a^2}\right)^3}} \ge \frac{a^4}{a^4 + b^4 + c^4}. \quad (1)$$

Tương tự:
$$\frac{1}{\sqrt{1 + \left(\dfrac{2ca}{b^2}\right)^3}} \ge \frac{b^4}{a^4 + b^4 + c^4}; \quad (2) \qquad \frac{1}{\sqrt{1 + \left(\dfrac{2ab}{c^2}\right)^3}} \ge \frac{c^4}{a^4 + b^4 + c^4}. \quad (3)$$

Cộng theo vế các BĐT (1), (2), (3) ta được:
$$\frac{1}{\sqrt{1 + \left(\dfrac{2bc}{a^2}\right)^3}} + \frac{1}{\sqrt{1 + \left(\dfrac{2ca}{b^2}\right)^3}} + \frac{1}{\sqrt{1 + \left(\dfrac{2ab}{c^2}\right)^3}} \ge \frac{a^4 + b^4 + c^4}{a^4 + b^4 + c^4} = 1.$$

Vậy $\dfrac{x}{\sqrt{x^2 + 8yz}} + \dfrac{y}{\sqrt{y^2 + 8zx}} + \dfrac{z}{\sqrt{z^2 + 8xy}} \ge 1$. Đẳng thức xảy ra khi và chỉ khi $x = y = z$.

*Nhận xét.* Từ bài này có thể mở rộng thành hai bài mới như sau:
1. Cho $x, y, z$ là ba số thực dương và $0 \le \alpha \le 1$. Chứng minh rằng:
   $$\frac{x}{\sqrt{x^2 + 8yz - \alpha x}} + \frac{y}{\sqrt{y^2 + 8zx - \alpha y}} + \frac{z}{\sqrt{z^2 + 8xy - \alpha z}} \ge \frac{3}{3 - \alpha}.$$
2. Cho $x, y, z$ là ba số thực dương và $p, q \in \mathbb{Z}^+, p \ge 2q$. Chứng minh rằng:
   $$\frac{x}{\sqrt[p]{(x^2 + 8yz)^q}} + \frac{y}{\sqrt[p]{(y^2 + 8zx)^q}} + \frac{z}{\sqrt[p]{(z^2 + 8xy)^q}} \ge (x + y + z)^{\frac{p - 2q}{p}}.$$

*NGÔ VĂN THÁI (GV THPT Phạm Quang Thẩm, Vũ Thư, Thái Bình)*

## BÀI TẬP ĐỀ NGHỊ

**Bài 13.** Tìm số nguyên dương $k$ nhỏ nhất sao cho trong $k$ số tùy ý của tập hợp $\{1, 2, 3, \dots, 50\}$ luôn tồn tại hai số $a$ và $b$ thỏa mãn điều kiện $ab$ chia hết cho $a + b$.

**Bài 14.** Tìm tất cả các hàm số $f : \mathbb{Z} \to \mathbb{Z}$ sao cho với mọi số nguyên $a, b, c$ thỏa mãn $a + b + c = 0$ đẳng thức sau đây đúng:
$$f^2(a) + f^2(b) + f^2(c) = 2f(a)f(b) + 2f(b)f(c) + 2f(c)f(a),$$
ở đây kí hiệu $\mathbb{Z}$ là tập hợp các số nguyên.

*VŨ ĐÌNH HÒA (GV khoa Công nghệ thông tin, ĐHSP Hà Nội)*

---

## Thơ chào mừng Ngày Nhà giáo Việt Nam 20/11

### Người đưa đò
*Nguyễn Quang Thi (Trường THPT Bảo Lộc, Lâm Đồng)*

> Đã bao lần đưa khách sang sông
> Vẫn nghe xao xuyến ở trong lòng
> Dẫu nhọc nhằn cũng không quản ngại
> Trò thành đạt thầy lòng thêm vui
>
> Có gì bâng khuâng mà nhớ mãi
> Mỗi chuyến đò là chuỗi yêu thương
> Lòng nặng trĩu đong đầy kỷ niệm
> Ngày hiến chương ôn lại những chuyến đò
>
> Đẹp sao giai điệu nghề cao quý
> Xây cho đời bao thế hệ tương lai
> Bằng tâm hồn, hát bài ca sư phạm
> Để thỏa lòng đưa khách sang sông
>
> Cho hôm nay và mãi mai sau
> Trọn đam mê, đưa đò làm lẽ sống
> Dẫu vui buồn, chua ngọt, đắng cay
> Luôn cho đời bài hát hăng say
> Bài hát - Nghề sư phạm

### Bài thơ tặng thầy
*Bùi Minh Đức (SV khoa Toán Tin, ĐHSP Hà Nội)*

> Tôi viết bài thơ tặng thầy tôi,
> Người lái đò trên dòng sông thơ mộng.
> Viết ánh trăng khuya trên chồng giáo án,
> Chờ những sớm mai ánh bình minh sáng bừng bục giảng,
> Bụi phấn rơi chẳng ngại trắng mái đầu...
>
> Lữ khách qua sông bước tiếp những nhịp cầu,
> Hành trang mang theo là dòng sông tri thức.
> Mang theo cả bài giảng văn đầu đời vừa học:
> Yêu quê hương mình qua những lũy tre xanh..
>
> Yêu những dòng kênh, ngọn suối mát lành
> Vẫn mãi ngàn xưa từ thượng nguồn trôi xuôi về biển
> Ngã rẽ nghìn khơi giữa dòng đời mải miết
> Cũng hướng về duy chỉ một nơi...
>
> Những phi công làm chủ bầu trời,
> Bác sĩ, kỹ sư, mỗi cuộc đời mỗi người mỗi việc,
> Đều hết thảy ra đi từ mái trường thân thuộc,
> Nơi học những bài văn rằng “Uống nước nhớ nguồn”...
