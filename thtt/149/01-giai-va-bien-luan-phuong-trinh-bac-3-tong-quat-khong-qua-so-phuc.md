---
layout: thtt_article
title: "Giải và biện luận phương trình bậc 3 tổng quát không qua số phức"
slug: "01-giai-va-bien-luan-phuong-trinh-bac-3-tong-quat-khong-qua-so-phuc"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Văn Mậu"
issue: 149
month: "5–6"
year: 1986
magazine_pages: "1–2"
lang: vi
permalink: /thtt/149/01-giai-va-bien-luan-phuong-trinh-bac-3-tong-quat-khong-qua-so-phuc/
---

Hiện nay, việc giải và biện luận phương trình bậc hai tổng quát

$$x^2 + bx + c = 0 \tag{1}$$

đã trở nên rất quen thuộc đối với các bạn đã và đang học ở các lớp cuối bậc phổ thông trung học. Nhiều người trong chúng ta cũng đã có dịp làm quen với việc giải phương trình bậc 3 và bậc 4. Tuy nhiên, ngay đối với việc giải và biện luận phương trình bậc 3 tổng quát

$$x^3 + ax^2 + bx + c = 0 \tag{2}$$

khi các hệ số $a, b, c$ là các số thực, đều được trình bày dưới quan điểm của lý thuyết trường số phức (công thức Các-đa-nô). Điều đó đã gây trở ngại chính trong việc tiếp thu và giải quyết trọn vẹn nhiều loại bài toán sơ cấp thường gặp trong chương trình phổ thông. Đặc biệt, khi các phương pháp nhẩm nghiệm không còn hiệu lực thì việc giải (2) được các học sinh xem như hết hy vọng. Vì vậy, vấn đề đặt ra là: Phải chăng có thể giải và biện luận phương trình (2) một cách trọn vẹn mà không cần phải «viện trợ» đến các khái niệm về số phức. Trong bài này, chúng tôi sẽ giới thiệu với các bạn một cách giải phương trình (2). Tuy nhiên, phương pháp giải sẽ có ý nghĩa thực tế nếu nó đáp ứng được các yêu cầu: đơn giản, dễ hiểu và ngắn gọn. Chúng tôi hy vọng ở sự tìm tòi, sáng tạo của các bạn yêu toán, mong muốn các bạn tìm được những lời giải tối ưu nhất, hay nhất.

## §1. Giải phương trình bậc hai theo kiểu lượng giác

Đặt $x = t - b/2$, ta có thể viết (1) như sau:

$$2t^2 - 1 = m \tag{1'}$$

trong đó $m = \frac{1}{2}(b^2 - 4c) - 1$.

1) Nếu $m < -1$ thì $(1')$ vô nghiệm vì vế trái lớn hơn hay bằng $-1$.

2) Nếu $m > 1$. Đặt $m = \frac{1}{2}\left(u + \frac{1}{u}\right)$ (lấy $u = m + \sqrt{m^2 - 1}$) thì $(1')$ có 2 nghiệm:

$$t = \pm \frac{1}{2}\left(\sqrt{u} + \frac{1}{\sqrt{u}}\right).$$

3) Nếu $|m| \le 1$. Đặt $m = \cos\varphi$ thì $(1')$ có 2 nghiệm $t = \pm \cos(\varphi/2)$.

*Nhận xét:* Cách giải này rõ ràng không tối ưu bằng phương pháp đã được trình bày trong các sách giáo khoa. Tuy nhiên, nó gợi cho ta mối quan hệ mật thiết giữa hàm số bậc 2 và đẳng thức $\cos 2\varphi = 2\cos^2\varphi - 1$.

## §2. Giải phương trình (2)

Đặt $x = t - a/3$, ta có thể viết (2) như sau:

$$t^3 + pt + q = 0 \tag{2'}$$

trong đó:

$$p = -\frac{a^2}{3} + b; \qquad q = 2\left(\frac{a}{3}\right)^3 - \frac{ab}{3} + c.$$

1) Nếu $p > 0$. Đặt $t = 2\sqrt{\frac{p}{3}}\,v$, ta đưa $(2')$ về dạng:

$$4v^3 + 3v = m \tag{2''}$$

trong đó $m = -\dfrac{q}{2\sqrt{(p/3)^3}}$.

Nhận xét rằng, phương trình $(2'')$ chỉ có một nghiệm duy nhất, vì nếu $v_0$ là nghiệm thì:

$$4(v^3 - v_0^3) + 3(v - v_0) = 0$$

hay

$$(v - v_0)(4v^2 + 4vv_0 + 4v_0^2 + 3) = 0,$$

mà $4v^2 + 4vv_0 + 4v_0^2 + 3 > 0$.

Chọn $\alpha = m + \sqrt{m^2 + 1}$ thì $m = \frac{1}{2}\left(\alpha - \frac{1}{\alpha}\right)$. Khi đó nghiệm duy nhất của $(2'')$ là

$$v = \frac{1}{2}\left(\sqrt[3]{\alpha} - \frac{1}{\sqrt[3]{\alpha}}\right)$$

(dễ dàng kiểm tra trực tiếp).

2) Nếu $p = 0$ thì $(2')$ có nghiệm duy nhất

$$t = -\sqrt[3]{q}.$$

3) Xét $p < 0$. Đặt $t = 2\sqrt{-\frac{p}{3}}\,v$, ta đưa $(2')$ về dạng:

$$4v^3 - 3v = m \tag{2'''}$$

trong đó

$$m = -\frac{q}{2\sqrt{(-p/3)^3}}.$$

a) Nếu $|m| > 1$ thì $(2''')$ chỉ có 1 nghiệm duy nhất. Thật vậy, nếu $v_1$ là nghiệm thì $4(v^3 - v_1^3) - 3(v - v_1) = 0$ và $|v_1| > 1$, hay

$$(v - v_1)(4v^2 + 4vv_1 + 4v_1^2 - 3) = 0 \iff (v - v_1)\Big[\underbrace{(2v + v_1)^2 + 3(v_1^2 - 1)}_{>\,0}\Big] = 0.$$

Chọn $\beta = m + \sqrt{m^2 - 1}$ thì $m = \frac{1}{2}\left(\beta + \frac{1}{\beta}\right)$. Khi đó nghiệm duy nhất của $(2''')$ là

$$v = \frac{1}{2}\left(\sqrt[3]{\beta} + \frac{1}{\sqrt[3]{\beta}}\right)$$

(bạn đọc tự kiểm chứng).

b) Nếu $|m| \le 1$ thì đặt $m = \cos\varphi$ ($0 \le \varphi \le \pi$). Khi đó, dựa vào công thức $\cos\varphi = 4\cos^3(\varphi/3) - 3\cos(\varphi/3)$, ta được các nghiệm của $(2''')$ là:

$$v_1 = \cos(\varphi/3); \qquad v_2 = \cos\big((\varphi + 2\pi)/3\big); \qquad v_3 = \cos\big((\varphi + 4\pi)/3\big).$$

Thay ngược trở lại, ta được các nghiệm tương ứng của (2).
