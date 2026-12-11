---
layout: thtt_article
title: "Giải trí toán học: Bảng ô vuông các số chính phương & Toán học muôn màu: Bánh xe răng cưa trong đồng hồ"
slug: "14-giai-tri-toan-hoc-va-toan-hoc-muon-mau"
section: "Bìa 3"
author: "Đan Quỳnh, Phi Phi"
issue: 385
month: "07"
year: 2009
magazine_pages: "Bìa 3, 31"
pages: "Bìa 3, 31"
lang: vi
permalink: /thtt/385/14-giai-tri-toan-hoc-va-toan-hoc-muon-mau/
---

## Giải trí toán học: Bảng ô vuông các số chính phương

*Bạn hãy điền vào mỗi ô vuông trống ở bảng bên một chữ số từ $2$ đến $9$ để chúng lập thành các số mà khi đọc các số theo hàng hoặc theo cột (từ trên xuống dưới) đều được các số chính phương.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/14-bang-so-chinh-phuong.svg' | relative_url }}" alt="Bảng ô vuông các số chính phương">
  <figcaption>Bảng ô vuông các số chính phương (Đan Quỳnh)</figcaption>
</figure>

*(Đan Quỳnh)*

---

## Toán học muôn màu: Giải đáp «Bánh xe răng cưa trong đồng hồ»

*(Đề đăng trên THTT số 380, tháng 2/2009 — Bìa 3 & tiếp trang 31)*

Nếu bánh xe $\mathcal{C}_1$ quay mà kéo theo bánh xe $\mathcal{C}_2$ quay khi chúng có răng cưa ăn khớp với nhau hoặc khi chúng đồng tâm gắn chặt với nhau thì ta gọi là bánh $\mathcal{C}_1$ *truyền chuyển động* sang bánh xe $\mathcal{C}_2$ và kí hiệu là $\mathcal{C}_1\;\mathbf{T}\;\mathcal{C}_2$. Giả sử khi truyền chuyển động bánh xe $\mathcal{C}_1$ quay được $t_1$ vòng, còn bánh xe $\mathcal{C}_2$ quay được $t_2$ vòng (không kể hướng quay) thì ta gọi $t_{1,2} = \dfrac{t_1}{t_2}$ là *tỉ số vòng quay* từ $\mathcal{C}_1$ sang $\mathcal{C}_2$.

Nếu $\mathcal{C}_1$ và $\mathcal{C}_2$ đồng tâm gắn chặt với nhau thì $t_1 = t_2$ nên $t_{1,2} = 1$. Nếu $\mathcal{C}_1$ (có $S_1$ răng cưa) quay ăn khớp với $\mathcal{C}_2$ (có $S_2$ răng cưa) thì $t_{1,2} = \dfrac{t_1}{t_2} = \dfrac{S_2}{S_1}$. Ta thấy quan hệ truyền chuyển động có tính chất đối xứng (nếu $\mathcal{C}_1\;\mathbf{T}\;\mathcal{C}_2$ thì $\mathcal{C}_2\;\mathbf{T}\;\mathcal{C}_1$ và $t_{1,2} = \dfrac{1}{t_{2,1}}$) và tính chất bắc cầu (nếu $\mathcal{C}_1\;\mathbf{T}\;\mathcal{C}_2$ và $\mathcal{C}_2\;\mathbf{T}\;\mathcal{C}_3$ thì $\mathcal{C}_1\;\mathbf{T}\;\mathcal{C}_3$ và $t_{1,3} = t_{1,2}\cdot t_{2,3}$).

Trên Hình 1 và Hình 2 vẽ các đường tròn $\mathcal{C}'_i$ tương ứng với bánh xe $\mathcal{C}_i$ ($\mathcal{C}'_i$ đi qua trung điểm các cạnh răng cưa của $\mathcal{C}_i$, $i = 1, 2, \dots, 11$). Gọi số răng cưa của $\mathcal{C}_i$ và bán kính của $\mathcal{C}'_i$ tương ứng là $S_i$ và $r_i$ ($i = 1, 2, \dots, 11$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/14-banh-xe-h1.svg' | relative_url }}" alt="Hình 1 — Hệ bánh xe truyền chuyển động từ kim phút sang kim giờ">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/14-banh-xe-h2.svg' | relative_url }}" alt="Hình 2 — Hệ bánh xe truyền chuyển động từ kim phút sang kim giây">
  <figcaption>Hình 2</figcaption>
</figure>

**1)** Trên Hình 1 do tính bắc cầu của quan hệ truyền chuyển động mà $\mathcal{C}_1$ ăn khớp với $\mathcal{C}_2$, $\mathcal{C}_2$ gắn chặt với $\mathcal{C}_3$, $\mathcal{C}_3$ ăn khớp với $\mathcal{C}_4$ nên ta có $t_{1,4} = t_{1,2}\cdot t_{2,3}\cdot t_{3,4}$; vì $t_{2,3} = 1$ suy ra

$$t_{1,4} = t_{1,2}\cdot t_{3,4} \qquad (1)$$

trong đó $t_{1,2} = \dfrac{S_2}{S_1} = \dfrac{64}{16} = 4$ $(2)$.

Khi bánh xe $\mathcal{C}_1$ (tâm gắn với đuôi kim phút) quay được $12$ vòng thì bánh xe $\mathcal{C}_4$ (tâm gắn với đuôi kim giờ) phải quay được $1$ vòng, nghĩa là $t_{1,4} = \dfrac{t_1}{t_4} = 12$. Thay giá trị của $t_{1,4}$ và $t_{1,2}$ vào $(1)$ có $12 = 4\cdot\dfrac{S_4}{S_3}$, suy ra $S_4 = 3S_3$ $(3)$. Do $S_3$ và $S_4$ đều nằm trong khoảng từ $16$ đến $80$ và đều chia hết cho $8$ thì chỉ xảy ra hai trường hợp là $(S_3, S_4)$ bằng $(16, 48)$ hoặc $(24, 72)$. Từ $(2), (3)$ tương ứng lấy $r_2 = 4r_1$ và $r_4 = 3r_3$. Từ đó và giả thiết $r_1 + r_2 = r_3 + r_4 = 1\text{ (cm)}$ suy ra $r_1 = 0,2\text{ (cm)}$, $r_2 = 0,8\text{ (cm)}$, $r_3 = 0,25\text{ (cm)}$, $r_4 = 0,75\text{ (cm)}$.

**2)** Trên Hình 2 bánh xe $\mathcal{C}_5$ ăn khớp với $\mathcal{C}_6$, $\mathcal{C}_6$ gắn chặt với $\mathcal{C}_7$, $\mathcal{C}_7$ ăn khớp với $\mathcal{C}_8$, $\mathcal{C}_8$ gắn chặt với $\mathcal{C}_9$, $\mathcal{C}_9$ ăn khớp với $\mathcal{C}_{10}$, $\mathcal{C}_{10}$ ăn khớp với $\mathcal{C}_{11}$, $\mathcal{C}_{11}$ đồng tâm với $\mathcal{C}_5$ và $\mathcal{C}_1$. Do sự truyền chuyển động từ $\mathcal{C}_5$ đến $\mathcal{C}_{11}$ ta có hệ thức

$$t_{5,11} = t_{5,6}\cdot t_{6,7}\cdot t_{7,8}\cdot t_{8,9}\cdot t_{9,10}\cdot t_{10,11} = t_{5,6}\cdot t_{7,8}\cdot t_{9,10}\cdot t_{10,11} \qquad (4)$$

(chú ý rằng số lần quay ăn khớp là số chẵn để các kim đồng hồ quay cùng chiều), trong đó $t_{5,6} = \dfrac{S_6}{S_5} = \dfrac{24}{72} = \dfrac{1}{3}$ $(5)$.

Khi $\mathcal{C}_5$ (tâm gắn với đuôi kim phút) quay được $1$ vòng thì $\mathcal{C}_{11}$ (tâm gắn với đuôi kim giây) phải quay được $60$ vòng, tức là $t_{5,11} = \dfrac{1}{60}$. Từ đó và $(4)$ ta có

$$\frac{1}{60} = \frac{1}{3}\cdot\frac{S_8}{S_7}\cdot\frac{S_{10}}{S_9}\cdot\frac{S_{11}}{S_{10}} \Rightarrow \frac{S_7}{S_8}\cdot\frac{S_9}{S_{10}}\cdot\frac{S_{10}}{S_{11}} = 20.$$

Từ sự phân tích $20 = 5\cdot 4\cdot 1$ ta có thể chọn (Hình 2): $S_7 = 5S_8$, $S_9 = 4S_{10}$ và $S_{10} = S_{11}$ $(6)$.

Vì $S_7, S_8, S_9, S_{10}, S_{11}$ đều nằm trong khoảng từ $16$ đến $80$ và đều chia hết cho $8$ nên có thể chọn $S_7 = 80$ (răng), $S_8 = 16$ (răng), $S_9 = 64$ (răng), $S_{10} = S_{11} = 16$ (răng). Từ $(4), (5), (6)$ lấy $r_5 = 3r_6$, $r_7 = 5r_8$ và $r_9 = 4r_{10} = 4r_{11}$. Theo giả thiết $O_5O_6 = 1\text{ (cm)}$, chọn $O_6O_8 = 1,2\text{ (cm)}$, $O_8O_{10} = 1\text{ (cm)}$ và $O_5O_{10} = 0,4\text{ (cm)}$. Lúc đó $r_5 = 0,75\text{ (cm)}$, $r_6 = 0,25\text{ (cm)}$, $r_7 = 1\text{ (cm)}$, $r_9 = 0,8\text{ (cm)}$, $r_8 = r_{10} = r_{11} = 0,2\text{ (cm)}$.

Việc xét tương tự ứng với các cách phân tích khác của $20$ dành cho bạn đọc.

**Nhận xét.** Bạn Lê Đình Tuấn, 10A3, K37, THPT chuyên Phan Bội Châu, TP. Vinh, Nghệ An có lời giải tương đối tốt, được nhận tặng phẩm. *(Phi Phi)*

---

## Giới thiệu sách mới: Các bài toán chọn lọc 45 năm Tạp chí Toán học và Tuổi trẻ

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/photos/14-sach-45-nam.webp' | relative_url }}" alt="Bìa sách Các bài toán chọn lọc 45 năm Tạp chí Toán học và Tuổi trẻ">
  <figcaption>Các bài toán chọn lọc 45 năm Tạp chí Toán học và Tuổi trẻ (1964 – 2009)</figcaption>
</figure>

Nhân kỉ niệm 45 năm xuất bản (1964 – 2009), Tạp chí Toán học và Tuổi trẻ trân trọng giới thiệu với bạn đọc cuốn sách **«Các bài toán chọn lọc 45 năm Tạp chí Toán học và Tuổi trẻ»**. Cuốn sách bao gồm $450$ đề toán hay với nhiều cách giải thú vị được chọn lọc từ chuyên mục *"Đề ra kì này"* trên Tạp chí THTT, sắp xếp theo phân môn: Số học và Tổ hợp, Đại số, Hình học và phân chia theo cấp học (THCS và THPT). Sách dày $300$ trang, khổ $19 \times 26,5\text{ cm}$, giá bìa $48\,500$ đồng, phát hành vào tháng 8/2009.
