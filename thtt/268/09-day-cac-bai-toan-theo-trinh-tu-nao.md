---
layout: thtt_article
title: "Dạy các bài toán theo trình tự nào?"
slug: "09-day-cac-bai-toan-theo-trinh-tu-nao"
section: "Diễn đàn dạy học toán"
author: "Lê Thống Nhất (Cựu SV Khoa Toán, ĐHSP Vinh)"
issue: 268
month: "10"
year: 1999
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/268/09-day-cac-bai-toan-theo-trinh-tu-nao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Từ khi còn là cậu học sinh chuyên toán, rồi giảng dạy ở khối chuyên và khoa Toán ĐHSP Vinh, đã bao lần tôi suy tư từ những bài toán nhỏ. Sự suy tư của người thầy giúp mình có thêm bài toán mới, có thêm những lời phân tích hay trên bục giảng. Sự suy tư của cậu học trò cho mình những sáng tạo nho nhỏ, là những ngọn lửa âm ỉ thắp sáng lòng say mê Toán học. Ở diễn đàn này, tôi muốn tâm sự với các bạn một ý mà người thầy và người trò đều nên thử thao tác.

## 1. Bài toán này từ đâu ra?

Gặp một bài toán hay, nhiều khi ta tự hỏi: Tác giả của nó làm sao mà nghĩ ra bài toán này? Chỉ xin dự đoán một con đường nào đó, các bạn nhé.

Xét $\triangle ABC$ với các kí hiệu quen biết: $BC = a, CA = b, AB = c$; các đường trung tuyến có độ dài $m_a, m_b, m_c$, các đường phân giác trong có độ dài $l_a, l_b, l_c$.

**Bài toán xuất phát 1.** Trong mọi tam giác $ABC$ ta có:
$$m_a^2 = \frac{1}{4}(2b^2 + 2c^2 - a^2).$$

Kết quả này là quen biết với tất cả các bạn! Ta thử "suy tư" thêm xem sao. Sẽ có 2 hệ thức tương tự cho $m_b^2$ và $m_c^2$. Từ đó có ngay:
$$m_a^2 + m_b^2 + m_c^2 = \frac{3}{4}(a^2 + b^2 + c^2).$$

Lại viết:
$$\begin{aligned}
m_a^2 &= \frac{1}{4}\big[b^2 + c^2 + (b^2 + c^2 - a^2)\big] \\
&= \frac{1}{4}\big[b^2 + c^2 + 2bc\cos A\big] = \frac{1}{4}\left[(b - c)^2 + 4bc\cos^2\frac{A}{2}\right] \\
&\ge bc\cos^2\frac{A}{2}.
\end{aligned}$$

Do đó ta có bài toán:

**Bài toán 1.1.** Trong mọi tam giác $ABC$ ta có $m_a \ge \sqrt{bc}\cos\dfrac{A}{2}$.

Tương tự, có bất đẳng thức cho $m_b, m_c$ và dẫn đến:

**Bài toán 1.2.** Trong mọi tam giác $ABC$ ta có:
$$m_a m_b m_c \ge abc \cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}$$
hay là:
$$\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} \le \frac{m_a m_b m_c}{abc}.$$

Lại viết:
$$m_a^2 = \frac{1}{4}\big[2b^2 + 2c^2 - a^2\big] \ge \frac{1}{4}\big[(b + c)^2 - a^2\big] = \frac{1}{4}(b + c + a)(b + c - a) = p(p - a).$$

Do đó ta được:

**Bài toán 1.3.** Trong mọi tam giác $ABC$ ta có:
$$m_a \ge \sqrt{p(p - a)}.$$

Tương tự sẽ có bất đẳng thức cho $m_b, m_c$ và dẫn đến:

**Bài toán 1.4.** Trong mọi tam giác $ABC$ ta có:
1) $m_a + m_b + m_c \ge \sqrt{p}\big(\sqrt{p - a} + \sqrt{p - b} + \sqrt{p - c}\big)$
2) $m_a m_b m_c \ge p\cdot S$.

Kinh nghiệm giảng dạy cho thấy rằng: *Sự sắp xếp theo một trình tự lôgíc các bài toán sẽ làm cho thầy và trò đỡ "vất vả" hơn trong việc dạy và học; trình tự đó nhiều khi là từ sự trả lời cho câu hỏi "Bài toán này từ đâu ra?"*.

## 2. Liệu "bắt chước" được không?

Xong một chuyện gì đó, nhiều khi ta tự hỏi: "Chuyện này kết thúc rồi sao?". Nhiều khi sự kết thúc của chuyện này lại là mở đầu của chuyện khác! Xong chuyện "trung tuyến" có thể "bắt chước" để có một "cái gì đó" cho một yếu tố khác của tam giác, chẳng hạn có thể tìm hiểu về "phân giác trong".

Hãy từ **bài toán xuất phát 2**: Trong mọi tam giác $ABC$ ta có:
$$l_a = \frac{2bc\cos\dfrac{A}{2}}{b + c}.$$

Vì $b + c \ge 2\sqrt{bc}$ nên suy ra:

**Bài toán 2.1.** Trong mọi tam giác $ABC$ ta có: $l_a \le \sqrt{bc}\cos\dfrac{A}{2}$.

Từ đó dẫn đến:

**Bài toán 2.2.** Trong mọi tam giác $ABC$ ta có:
$$l_a l_b l_c \le abc\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}$$
hay là:
$$\frac{l_a l_b l_c}{abc} \le \cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}.$$

Từ $\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}$ suy ra $\cos\dfrac{A}{2} = \sqrt{\dfrac{p(p - a)}{bc}}$.

Vậy: $l_a = \dfrac{2\sqrt{bc}}{b + c}\sqrt{p(p - a)} \le \sqrt{p(p - a)}$. Ta được:

**Bài toán 2.3.** Trong mọi tam giác $ABC$ ta có:
$$l_a \le \sqrt{p(p - a)}.$$

Lại "bắt chước" ta dẫn đến:

**Bài toán 2.4.** Trong mọi tam giác $ABC$ ta có:
1) $l_a + l_b + l_c \le \sqrt{3}\,p$.
2) $l_a l_b l_c \le p\cdot S$.

Kinh nghiệm giảng dạy cho thấy: *Nếu đặt hai hệ thống bài toán có cùng một kiểu phát triển tương tự nhau thì việc giảng dạy hệ thống bài toán này sẽ giúp cho học sinh tự sáng tạo và giải quyết hệ thống bài toán kia.*

Một điều xin để ngỏ lại: *Phối hợp hai hệ thống bài toán trên ta được những kết quả thú vị gì?*

Mong các bạn trao đổi thêm.
