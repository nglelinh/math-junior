---
layout: thtt_article
title: "Khai thác bài toán cơ bản trong SGK và SBT, hướng dẫn học sinh suy luận, khám phá"
slug: "khai-thac-bai-toan-co-ban-trong-sgk-va-sbt"
section: "Diễn đàn Dạy học Toán"
author: "Nguyễn Công Chuẩn (GV THPT chuyên Đại học Vinh, Nghệ An)"
issue: 577
month: 7
year: 2025
magazine_pages: "11–16"
pages: "11–16"
lang: vi
permalink: /thtt/577/khai-thac-bai-toan-co-ban-trong-sgk-va-sbt/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/photos/sec-diendan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Bài viết trao đổi cách xuất phát từ một bài toán cơ bản trong sách giáo khoa và sách bài tập Toán chương trình GDPT 2018 để hướng dẫn học sinh suy luận, liên hệ các kiến thức đã học và xâu chuỗi thành một hệ thống bài toán từ dễ đến khó về đường phân giác, tâm đường tròn nội tiếp và các bất đẳng thức tam giác.

**Bài toán gốc** *(Ví dụ 2, SBT Toán 10, tập 1, tr. 52, bộ sách Kết nối tri thức với cuộc sống).* Cho tam giác $$ABC$$. Trên cạnh $$BC$$ lấy điểm $$M$$ sao cho $$BM = 2MC$$.
a) Chứng minh rằng $$\overrightarrow{MB} + 2\overrightarrow{MC} = \vec{0}$$.
b) Chứng minh rằng $$\overrightarrow{AB} + 2\overrightarrow{AC} = 3\overrightarrow{AM}$$.

**Lời giải.**
a) Do $$M$$ thuộc cạnh $$BC$$ và $$BM = 2MC$$ nên $$\overrightarrow{MB}, \overrightarrow{MC}$$ ngược hướng và $$\lvert \overrightarrow{MB} \rvert = \lvert 2\overrightarrow{MC} \rvert$$, suy ra $$\overrightarrow{MB} = -2\overrightarrow{MC}$$, hay $$\overrightarrow{MB} + 2\overrightarrow{MC} = \vec{0}$$.

b) Ta có $$\overrightarrow{AB} + 2\overrightarrow{AC} = \overrightarrow{AM} + \overrightarrow{MB} + 2(\overrightarrow{AM} + \overrightarrow{MC}) = 3\overrightarrow{AM}$$.

Từ câu a) và tính chất đường phân giác trong tam giác, ta thu được chuỗi bài toán sau.

**Bài toán 1.** Cho tam giác $$ABC$$ với đường phân giác trong $$AD$$. Chứng minh rằng $$b\overrightarrow{DB} + c\overrightarrow{DC} = \vec{0}$$, với $$AB = c$$ và $$AC = b$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art03-fig01.svg' | relative_url }}" alt="Tam giác ABC với đường phân giác trong AD">
</figure>

**Lời giải.** Theo tính chất đường phân giác:

$$\frac{DB}{DC} = \frac{AB}{AC} = \frac{c}{b} \Leftrightarrow b\,DB = c\,DC.$$

Do $$b > 0, c > 0$$ và $$\overrightarrow{DB}, \overrightarrow{DC}$$ ngược hướng nên $$b\overrightarrow{DB} = -c\overrightarrow{DC}$$, hay $$b\overrightarrow{DB} + c\overrightarrow{DC} = \vec{0}$$.

Từ đó $$b(\overrightarrow{AB} - \overrightarrow{AD}) + c(\overrightarrow{AC} - \overrightarrow{AD}) = \vec{0} \Leftrightarrow (b+c)\overrightarrow{AD} = b\overrightarrow{AB} + c\overrightarrow{AC}$$, dẫn tới:

**Bài toán 2.** Cho tam giác $$ABC$$, kẻ phân giác trong $$AD$$. Đặt $$AB = c, AC = b$$. Chứng minh

$$\overrightarrow{AD} = \frac{b}{b+c}\overrightarrow{AB} + \frac{c}{b+c}\overrightarrow{AC}.$$

Gọi $$I$$ là tâm đường tròn nội tiếp tam giác $$ABC$$ và đặt $$BC = a, AC = b, AB = c$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art03-fig02.svg' | relative_url }}" alt="Tam giác ABC với phân giác AD, BI và tâm nội tiếp I">
</figure>

Từ Bài toán 1 ta có $$(b+c)\overrightarrow{ID} = b\overrightarrow{IB} + c\overrightarrow{IC}$$ (1). Lại có $$DB = \dfrac{ac}{b+c}$$, áp dụng Bài toán 1 cho tam giác $$ABD$$ có phân giác $$BI$$ được

$$\frac{ac}{b+c}\overrightarrow{IA} + c\overrightarrow{ID} = \vec{0} \Leftrightarrow (b+c)\overrightarrow{ID} = -a\overrightarrow{IA} \quad (2).$$

Từ (1) và (2) suy ra:

**Bài toán 3.** Cho tam giác $$ABC$$ ngoại tiếp đường tròn tâm $$I$$. Đặt $$BC = a, AC = b, AB = c$$. Chứng minh

$$a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}.$$

**Bài toán 4.** Đường tròn $$(I)$$ nội tiếp tam giác $$ABC$$ tiếp xúc với các cạnh $$BC, CA, AB$$ lần lượt tại $$M, N, P$$. Chứng minh rằng

$$a\overrightarrow{IM} + b\overrightarrow{IN} + c\overrightarrow{IP} = \vec{0}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art03-fig03.svg' | relative_url }}" alt="Đường tròn nội tiếp (I) tiếp xúc các cạnh tại M, N, P">
</figure>

**Lời giải.** Với $$p$$ là nửa chu vi tam giác $$ABC$$, ta có $$AP = AN = p - a$$, $$BM = BP = p - b$$, $$CN = CM = p - c$$. Do đó

$$\overrightarrow{IM} = \overrightarrow{IB} + \frac{BM}{BC}\overrightarrow{BC} = \overrightarrow{IB} + \frac{p-b}{a}(\overrightarrow{IC} - \overrightarrow{IB}) = \frac{p-c}{a}\overrightarrow{IB} + \frac{p-b}{a}\overrightarrow{IC},$$

hay $$a\overrightarrow{IM} = (p-c)\overrightarrow{IB} + (p-b)\overrightarrow{IC}$$ (3). Tương tự:

$$\begin{cases} b\overrightarrow{IN} = (p-a)\overrightarrow{IC} + (p-c)\overrightarrow{IA} & (4) \\ c\overrightarrow{IP} = (p-b)\overrightarrow{IA} + (p-a)\overrightarrow{IB} & (5). \end{cases}$$

Cộng vế theo vế (3), (4), (5) và dùng Bài toán 3 ta được $$a\overrightarrow{IM} + b\overrightarrow{IN} + c\overrightarrow{IP} = a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$$.

Tiếp theo, áp dụng $$AD^2 = \overrightarrow{AD}^2$$ và $$2\overrightarrow{AB}\cdot\overrightarrow{AC} = b^2 + c^2 - a^2$$ vào Bài toán 2:

$$AD^2 = \frac{b^2c^2 + b^2c^2 + bc(b^2+c^2-a^2)}{(b+c)^2} = \frac{bc\left[(b+c)^2 - a^2\right]}{(b+c)^2} = \frac{4bc}{(b+c)^2}p(p-a).$$

**Bài toán 5.** Cho tam giác $$ABC$$, kẻ phân giác trong $$AD$$. Chứng minh $$AD^2 = \dfrac{4bc}{(b+c)^2}p(p-a)$$.

Ký hiệu $$l_a, l_b, l_c$$ là độ dài ba đường phân giác trong, ta có công thức tương ứng cho $$l_a^2, l_b^2, l_c^2$$. Liên hệ với $$\cos^2\dfrac{A}{2} = \dfrac{1+\cos A}{2} = \dfrac{p(p-a)}{bc}$$, ta có:

**Bài toán 6.** Chứng minh $$l_a = \dfrac{2bc}{b+c}\cos\dfrac{A}{2}$$, $$l_b = \dfrac{2ca}{c+a}\cos\dfrac{B}{2}$$, $$l_c = \dfrac{2ab}{a+b}\cos\dfrac{C}{2}$$.

Đặc biệt hóa Bài toán 6 cho $$\widehat{A} = 120^\circ$$ và $$\widehat{A} = 60^\circ$$:

**Bài toán 7.** Chứng minh $$\widehat{A} = 120^\circ \Leftrightarrow \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{l_a}$$.

**Bài toán 8.** Chứng minh $$\widehat{A} = 60^\circ \Leftrightarrow \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{\sqrt{3}}{l_a}$$.

Vì $$\cos\dfrac{A}{2} < 1$$ nên $$l_a < \dfrac{2bc}{b+c} \Rightarrow \dfrac{1}{l_a} > \dfrac{1}{2}\left(\dfrac{1}{b} + \dfrac{1}{c}\right)$$. Cộng ba bất đẳng thức tương tự thu được:

**Bài toán 9.** Trong mọi tam giác $$ABC$$, chứng minh $$\dfrac{1}{l_a} + \dfrac{1}{l_b} + \dfrac{1}{l_c} > \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$$.

Lại viết $$\dfrac{1}{l_a} = \dfrac{1}{2}\left(\dfrac{1}{b}+\dfrac{1}{c}\right)\dfrac{1}{\cos\frac{A}{2}}$$. Nếu $$a > b$$ thì $$\dfrac{1}{b}+\dfrac{1}{c} > \dfrac{1}{a}+\dfrac{1}{c}$$ và $$\dfrac{1}{\cos\frac{A}{2}} > \dfrac{1}{\cos\frac{B}{2}}$$, suy ra $$l_a < l_b$$. Do đó:

**Bài toán 10** *(Định lý Steiner–Lehmus).* Tam giác $$ABC$$ là tam giác gì nếu $$l_a = l_b$$? *(Trả lời: tam giác cân tại $$C$$).*

**Bài toán 11.** Cho tam giác $$ABC$$ ngoại tiếp đường tròn tâm $$I$$. Chứng minh $$aIA^2 + bIB^2 + cIC^2 = abc$$.

**Lời giải.** Bình phương hai vế hệ thức $$a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$$ và thay $$2\overrightarrow{IA}\cdot\overrightarrow{IB} = IA^2 + IB^2 - AB^2$$ (và tương tự cho hai tích còn lại), ta thu được

$$(a+b+c)(aIA^2 + bIB^2 + cIC^2) = abc(a+b+c) \Leftrightarrow aIA^2 + bIB^2 + cIC^2 = abc.$$

Khai triển $$aMA^2 + bMB^2 + cMC^2 = a(\overrightarrow{MI}+\overrightarrow{IA})^2 + b(\overrightarrow{MI}+\overrightarrow{IB})^2 + c(\overrightarrow{MI}+\overrightarrow{IC})^2$$, kết hợp Bài toán 3 và 11 thu được:

**Bài toán 12.** Với mọi điểm $$M$$ ta có $$aMA^2 + bMB^2 + cMC^2 = abc + (a+b+c)MI^2$$.

**Bài toán 13.** Với mọi điểm $$M$$ ta có $$aMA^2 + bMB^2 + cMC^2 \ge abc$$ (đẳng thức khi $$M \equiv I$$).

**Bài toán 14.** Chứng minh $$(IA + IB + IC)^2 \le ab + bc + ca$$.

**Lời giải.** Chia hai vế Bài toán 11 cho $$abc$$ và áp dụng bất đẳng thức Cauchy–Schwarz:

$$1 = \frac{IA^2}{bc} + \frac{IB^2}{ca} + \frac{IC^2}{ab} \ge \frac{(IA + IB + IC)^2}{ab + bc + ca} \Leftrightarrow (IA + IB + IC)^2 \le ab + bc + ca.$$

**Bài toán 15.** Chứng minh $$\dfrac{IA \cdot IB \cdot IC}{aIA^2 + bIB^2 + cIC^2} \le \dfrac{1}{3\sqrt{3}}$$.

**Lời giải.** Áp dụng bất đẳng thức AM–GM cho đẳng thức $$\dfrac{IA^2}{bc} + \dfrac{IB^2}{ca} + \dfrac{IC^2}{ab} = 1$$:

$$1 \ge 3\sqrt[3]{\frac{IA^2 \cdot IB^2 \cdot IC^2}{a^2b^2c^2}} \Leftrightarrow \frac{IA \cdot IB \cdot IC}{abc} \le \frac{1}{3\sqrt{3}}.$$

Từ công thức $$l_a^2 = \dfrac{4bc}{(b+c)^2}p(p-a)$$ và $$(b+c)^2 \ge 4bc$$, suy ra $$l_a^2 \le p(p-a)$$, $$l_b^2 \le p(p-b)$$, $$l_c^2 \le p(p-c)$$. Ta giải ngay các bài toán sau:

**Bài toán 16.** Tam giác $$ABC$$ là tam giác gì nếu $$l_a^2 = p(p-a)$$?

**Bài toán 17.** Trong mọi tam giác $$ABC$$, chứng minh:
a) $$l_a^2 + l_b^2 + l_c^2 \le p^2$$;
b) $$l_a l_b l_c \le pS$$.

**Bài toán 18.** Trong mọi tam giác $$ABC$$, chứng minh $$l_a l_b + l_b l_c + l_c l_a \le p^2$$.

**Bài toán 19** *(T8/553).* Trong mọi tam giác $$ABC$$, chứng minh $$\dfrac{a^2}{l_b l_c} + \dfrac{b^2}{l_c l_a} + \dfrac{c^2}{l_a l_b} \ge 4$$.

Liên hệ với bán kính đường tròn bàng tiếp $$r_a, r_b, r_c$$ thỏa $$S = (p-a)r_a = (p-b)r_b = (p-c)r_c$$:

$$l_a r_a \le \sqrt{p(p-a)}\cdot\frac{S}{p-a} = p\sqrt{(p-b)(p-c)} \le p\cdot\frac{a}{2}.$$

Tương tự $$l_b r_b \le p\cdot\dfrac{b}{2}$$, $$l_c r_c \le p\cdot\dfrac{c}{2}$$, suy ra:

**Bài toán 20.** Chứng minh $$l_a r_a + l_b r_b + l_c r_c \le p^2$$.

**Bài toán 21.** Chứng minh $$\dfrac{a^2}{l_a r_a} + \dfrac{b^2}{l_b r_b} + \dfrac{c^2}{l_c r_c} \ge 4$$.

Từ $$l_a^2 \le p(p-a)$$ ta có $$\sqrt{3}\,l_a \le \sqrt{p \cdot 3(p-a)} \le \dfrac{p + 3(p-a)}{2} = b + c - \dfrac{a}{2}$$, hay $$\dfrac{a}{2} + \sqrt{3}\,l_a \le b + c$$.

**Bài toán 22.** Tam giác $$ABC$$ là tam giác gì nếu $$\dfrac{a}{2} + \sqrt{3}\,l_a = b + c$$?

**Bài toán 23.** Chứng minh $$l_a + l_b + l_c \le \sqrt{3}\,p$$.

**Bài toán 24.** Chứng minh:
a) $$\dfrac{1}{l_a} + \dfrac{1}{l_b} + \dfrac{1}{l_c} \ge \dfrac{3\sqrt{3}}{p}$$;
b) $$\dfrac{1}{l_a^2} + \dfrac{1}{l_b^2} + \dfrac{1}{l_c^2} \ge \dfrac{9}{p^2}$$.

So sánh với trung tuyến $$m_a^2 = \dfrac{2(b^2+c^2)-a^2}{4} \ge \dfrac{(b+c)^2 - a^2}{4} = p(p-a) \ge l_a^2 \Rightarrow l_a \le m_a$$, ta được:

**Bài toán 25.** Chứng minh:
a) $$l_a + l_b + l_c \le m_a + m_b + m_c$$;
b) $$l_a l_b l_c \le m_a m_b m_c$$;
c) $$m_a l_a + m_b l_b + m_c l_c \le \dfrac{3}{4}(a^2 + b^2 + c^2)$$.

**Bài toán 26.** Chứng minh $$\dfrac{h_a}{l_a} + \dfrac{h_b}{l_b} + \dfrac{h_c}{l_c} \ge 3\sqrt[3]{\dfrac{2r}{R}}$$.

**Lời giải.** Ta có $$l_a l_b l_c \le pS$$ và $$h_a h_b h_c = \dfrac{8S^3}{abc} = \dfrac{2S^2}{R}$$. Theo AM–GM:

$$\frac{h_a}{l_a} + \frac{h_b}{l_b} + \frac{h_c}{l_c} \ge 3\sqrt[3]{\frac{h_a h_b h_c}{l_a l_b l_c}} \ge 3\sqrt[3]{\frac{2S^2}{R} \cdot \frac{1}{pS}} = 3\sqrt[3]{\frac{2r}{R}}.$$

Đẳng thức xảy ra khi và chỉ khi tam giác $$ABC$$ đều.

Kết hợp các đánh giá quen thuộc theo bán kính ngoại tiếp $$R$$ ($$a^2+b^2+c^2 \le 9R^2$$, $$ab+bc+ca \le 9R^2$$, $$a+b+c \le 3\sqrt{3}\,R$$, $$abc \le 3\sqrt{3}\,R^3$$), ta thu được:

**Bài toán 27.** Cho tam giác $$ABC$$ ngoại tiếp đường tròn tâm $$I$$. Chứng minh:
a) $$IA + IB + IC \le 3R$$;
b) $$IA \cdot IB \cdot IC \le R^3$$;
c) $$\dfrac{1}{IA} + \dfrac{1}{IB} + \dfrac{1}{IC} \ge \dfrac{3}{R}$$;
d) $$\dfrac{1}{IA^2} + \dfrac{1}{IB^2} + \dfrac{1}{IC^2} \ge \dfrac{3}{R^2}$$.

**Bài toán 28.** Trong mọi tam giác $$ABC$$, chứng minh:
a) $$l_a + l_b + l_c \le \dfrac{9R}{2}$$;
b) $$l_a^2 + l_b^2 + l_c^2 \le \dfrac{27R^2}{4}$$;
c) $$l_a l_b + l_b l_c + l_c l_a \le \dfrac{27R^2}{4}$$;
d) $$\dfrac{1}{l_a} + \dfrac{1}{l_b} + \dfrac{1}{l_c} \ge \dfrac{2}{R}$$;
e) $$\dfrac{1}{l_a^2} + \dfrac{1}{l_b^2} + \dfrac{1}{l_c^2} \ge \dfrac{4}{3R^2}$$;
f) $$m_a l_a + m_b l_b + m_c l_c \le \dfrac{27R^2}{4}$$.

**Vấn đề mở cho bạn đọc.** Viết lại kết quả Bài toán 2 dưới dạng $$\overrightarrow{AD} = \dfrac{DC}{BC}\overrightarrow{AB} + \dfrac{DB}{BC}\overrightarrow{AC}$$. Hãy chứng minh công thức tổng quát: *Cho tam giác $$ABC$$ và điểm $$M$$ thuộc cạnh $$BC$$, khi đó*

$$\overrightarrow{AM} = \frac{MC}{BC}\overrightarrow{AB} + \frac{MB}{BC}\overrightarrow{AC}.$$
