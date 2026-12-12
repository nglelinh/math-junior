---
layout: thtt_article
title: "Không ai đuổi được chúng ta ra khỏi thiên đường của Lý thuyết tập hợp"
slug: 11-khong-ai-duoi-duoc-chung-ta-ra-khoi-thien-duong-cua-ly-thuyet-tap-hop
section: "Lịch sử toán học"
author: "Nguyễn Thủy Thanh (GV Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 505
month: "07"
year: 2019
magazine_pages: "38–42"
pages: [40, 41, 42, 43, 44]
lang: vi
permalink: /thtt/505/11-khong-ai-duoi-duoc-chung-ta-ra-khoi-thien-duong-cua-ly-thuyet-tap-hop/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/photos/header-lich-su-toan-hoc.webp' | relative_url }}" alt="Mục Lịch sử toán học">
</figure>

Câu hỏi đầu tiên hoàn toàn hợp lý cần có câu trả lời là: Tập hợp là gì? Tiếc thay, ít nhất là đến nay không thể đưa ra định nghĩa chặt chẽ về tập hợp. Khái niệm tập hợp thuộc vào số những khái niệm đơn giản nhất của toán học, không định nghĩa được qua các khái niệm khác mà chỉ có thể mô tả, giải thích thông qua các ví dụ. Các đối tượng tạo nên tập hợp được gọi là phần tử của tập hợp đó.

Bên cạnh tập hợp hữu hạn còn tồn tại những tập hợp mà khi đếm mãi mãi vẫn còn những phần tử chưa được đếm tới — gọi là tập hợp vô hạn. Hơn hai nghìn năm trước, Euclid đã khéo léo phát biểu: *"Số các số nguyên tố tồn tại nhiều hơn bất cứ một số lượng nào định gán cho nó"*, nghĩa là tập hợp các số nguyên tố là vô hạn. Chẳng hạn, tập hợp vô hạn "đơn giản" đầu tiên mà Thượng đế đã ban cho con người là tập hợp các số tự nhiên $\mathbb{N} = \{1, 2, 3, \dots, n, n+1, \dots\}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/photos/portrait-cantor.webp' | relative_url }}" alt="Chân dung Georg Cantor (1845–1918)">
<figcaption>Georg Cantor (1845–1918) — người sáng lập Lý thuyết tập hợp.</figcaption>
</figure>

Công lao bất tử của *G. Cantor* (1845–1918) là đã dám cả gan lao vào lĩnh vực "vô hạn" với quyết tâm thuần hóa nó. Theo *Nicolas Bourbaki*: *"Ngày nay, về mặt lôgic mọi người đều thừa nhận rằng toàn bộ nền toán học hiện đại đều có thể rút ra từ một nguồn duy nhất – Lý thuyết tập hợp (LTTH)."*

## Những kết quả cơ bản nhất của Lý thuyết tập hợp của G. Cantor

Trong cuốn *Cơ sở của Lý thuyết tập hợp* (1883), G. Cantor viết: *"Nói chung tôi hiểu tập hợp là một cái gì rất nhiều và có thể hình dung nó như một cái thống nhất, tức là một tập hợp bất kỳ các phần tử xác định liên kết với nhau thành một thể thống nhất bởi một quy luật nào đó."* Cùng với đó, ông đưa vào ý niệm về tập hợp rỗng ($\varnothing$) và thiết lập phép tương ứng đơn trị một–một giữa hai tập hợp $\mathcal{M}$ và $\mathcal{N}$. Khi $\mathcal{M} \sim \mathcal{N}$, ta nói chúng có cùng lực lượng (bản số), ký hiệu $\operatorname{card}\mathcal{M}$.

G. Cantor chỉ ra các ví dụ kinh điển:
- Tập $\mathbb{N}$ và $\mathbb{Z}$ có cùng lực lượng qua song ánh $f(n) = \begin{cases} \frac{n}{2} & \text{nếu } n \text{ chẵn} \\ \frac{1 - n}{2} & \text{nếu } n \text{ lẻ.} \end{cases}$
- Tập $\mathbb{N}$ và tập các số chẵn có cùng lực lượng qua $\varphi(n) = 2n$.
- Bằng phương pháp đường chéo, $\mathbb{N}$ tương đương với tập số hữu tỷ $\mathbb{Q}$, và thậm chí cả tập số đại số $\mathbb{A}$: dù $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{A}$, chúng đều có cùng lực lượng đếm được *alep-zero* $\aleph_0$.

Cantor định nghĩa: *Một tập hợp được gọi là vô hạn nếu nó chứa một tập hợp con thực sự có cùng lực lượng với toàn bộ tập hợp.*

Bằng phương pháp đường chéo nổi tiếng, Cantor chứng minh rằng tập số thực $\mathbb{R}$ (và mọi đoạn $[a, b]$, khoảng $(a, b)$) không đếm được, mang lực lượng *continuum* $C = \operatorname{card}\mathbb{R} > \aleph_0$. Ông còn chứng minh kết quả khiến chính ông kinh ngạc khi viết thư cho *R. Dedekind* (1877): *"Tập hợp các điểm của một hình vuông hay tập hợp các điểm của một hình lập phương (thậm chí cả mặt phẳng hay không gian 3 chiều) cũng chỉ có lực lượng $C$"*.

Hai thành tựu tinh vi nhất của LTTH "ngây thơ":
1. **Định lý Cantor – Bernstein (1898):** *Nếu mỗi tập hợp trong hai tập hợp cho trước là tương đương với một bộ phận của tập hợp kia thì các tập hợp đã cho tương đương với nhau.* (Được chứng minh bởi *Felix Bernstein*, học trò của R. Dedekind tại Göttingen.)
2. **Định lý Cantor (1878):** *Lực lượng của tập hợp mọi tập hợp con của tập hợp khác rỗng tùy ý $\mathcal{M}$ lớn hơn lực lượng chính của tập hợp $\mathcal{M}$.* Điều này sinh ra một dây chuyền vô hạn các lực lượng siêu hạn ngày càng lớn hơn, chứng tỏ không có bản số nào là lớn nhất.

Ông cũng xây dựng *số học các bản số siêu hạn*, trong đó $\alpha_0 + \aleph_0 = \aleph_0$ (với $\alpha_0$ hữu hạn) và $\aleph_0 + \aleph_0 = \aleph_0$.

## Không từ bỏ thiên đường của Lý thuyết tập hợp

Tư tưởng của Cantor nhận được sự khích lệ lớn từ *R. Dedekind* và *C. Weierstrass*, được thừa nhận rộng rãi tại Hội nghị Toán học Quốc tế lần thứ nhất tại Zürich năm 1897 và được *H. Poincaré* ca ngợi năm 1900 tại Paris. Tuy nhiên, việc phát hiện ra các nghịch lý — như *nghịch lý Cantor* (1895) và *nghịch lý Russell* (1902, "nghịch lý người thợ cạo râu") — đã tạo nên cuộc khủng hoảng lần thứ ba về cơ sở toán học. Cantor chịu nhiều công kích nặng nề từ *L. Kronecker* và cả những hoài nghi muộn hơn từ *Poincaré* (1908), song ông vẫn vững tin: *"Tôi tin LTTH của tôi chắc chắn như tảng đá."*

*D. Hilbert* đã đưa *Giả thuyết continuum* (tồn tại hay không tập hợp có lực lượng $m$ với $\aleph_0 < m < C$ — được *P. J. Cohen* giải quyết năm 1963) làm Bài toán thứ nhất trong danh sách "Các bài toán thế kỷ". *B. Russell* gọi Cantor là *"một trong những nhà tư tưởng vĩ đại nhất thế kỷ XIX"*, còn *D. Hilbert* dõng dạc khẳng định: **"Không ai đuổi được chúng ta ra khỏi Thiên Đường mà G. Cantor đã tạo ra."**
