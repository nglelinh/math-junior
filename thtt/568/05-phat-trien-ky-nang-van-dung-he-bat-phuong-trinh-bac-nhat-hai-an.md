---
layout: thtt_article
title: "Phát triển kỹ năng vận dụng kiến thức hệ bất phương trình bậc nhất hai ẩn vào giải quyết các bài toán thực tế"
slug: "phat-trien-ky-nang-van-dung-he-bat-phuong-trinh-bac-nhat-hai-an"
section: "Diễn đàn dạy học toán"
author: "Trần Văn Đức (GV THPT Cẩm Bình, Hà Tĩnh)"
issue: 568
month: 10
year: 2024
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/568/phat-trien-ky-nang-van-dung-he-bat-phuong-trinh-bac-nhat-hai-an/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Khi học chương hệ bất phương trình bậc nhất hai ẩn trong chương trình Toán 10 mới, nhiều học sinh nắm khá chắc kỹ thuật xác định miền nghiệm thuần túy nhưng lại lúng túng khi chuyển đổi bài toán có nội dung thực tế về mô hình toán học. Bài viết xây dựng hệ thống bài tập theo trình tự từ tìm miền nghiệm, tìm cực trị hàm tuyến tính đến các bài toán thực tiễn.

**Câu 1.** *Biểu diễn hình học tập nghiệm của hệ bất phương trình sau:*
$$\begin{cases} 3x + y \le 6 \\ x + y \le 4 \\ x \ge 0 \\ y \ge 0. \end{cases}$$

**Lời giải.** Vẽ các đường thẳng trên mặt phẳng tọa độ $Oxy$: $d_1: 3x + y = 6$; $d_2: x + y = 4$; $d_3: x = 0$ ($Oy$); $d_4: y = 0$ ($Ox$).

Do điểm $(1; 1)$ thỏa mãn mọi bất phương trình của hệ, miền nghiệm của từng bất phương trình là nửa mặt phẳng không bị tô đậm chứa điểm $(1; 1)$ (kể cả biên). Phần không bị tô đậm là miền nghiệm của hệ (kể cả biên).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-05-cau1.svg' | relative_url }}" alt="Miền nghiệm hệ bất phương trình Câu 1">
</figure>

**Câu 2.** *Cho $x, y$ thỏa mãn hệ bất phương trình*
$$\begin{cases} -x + 3y \le 3 \\ x \le 3 \\ 2x + 3y \ge 3. \end{cases}$$
*Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $F(x; y) = 2x - y$.*

**Lời giải.** Vẽ các đường thẳng $d_1: -x + 3y = 3$, $d_2: x = 3$, $d_3: 2x + 3y = 3$ trên mặt phẳng tọa độ $Oxy$.

Điểm $M(2; 1)$ thỏa mãn hệ nên thuộc miền nghiệm. Bỏ các nửa mặt phẳng không thỏa mãn, ta thu được miền nghiệm là tam giác $ABC$ không bị tô đậm (kể cả cạnh), với các đỉnh $A(0; 1)$, $B(3; 2)$, $C(3; -1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-05-cau2.svg' | relative_url }}" alt="Miền nghiệm tam giác ABC của Câu 2">
</figure>

Thay tọa độ các đỉnh vào $F(x; y) = 2x - y$:
$$F(0; 1) = -1;\quad F(3; 2) = 4;\quad F(3; -1) = 7.$$
Vậy giá trị lớn nhất của $F(x; y)$ bằng $7$ tại $(x; y) = (3; -1)$; giá trị nhỏ nhất bằng $-1$ tại $(x; y) = (0; 1)$.

**Câu 3.** *Một công ty cần thuê xe để chở $140$ người và $9$ tấn hàng. Nơi thuê xe có hai loại xe $A$ và $B$, trong đó loại $A$ có $10$ chiếc và loại $B$ có $9$ chiếc. Giá thuê mỗi chiếc xe loại $A$ là $4$ triệu đồng, loại $B$ là $3$ triệu đồng. Mỗi xe loại $A$ chở tối đa $20$ người và $0{,}6$ tấn hàng; mỗi xe loại $B$ chở tối đa $10$ người và $1{,}5$ tấn hàng.*
a) *Viết hệ bất phương trình biểu thị các điều kiện của bài toán và xác định miền nghiệm.*
b) *Gọi $f$ là chi phí thuê $x$ xe loại $A$ và $y$ xe loại $B$. Biểu diễn $f$ theo $x$ và $y$.*
c) *Cần thuê bao nhiêu xe mỗi loại để chi phí nhỏ nhất?*

**Lời giải.**
a) Gọi $x, y$ lần lượt là số xe loại $A$ và loại $B$ cần thuê ($0 \le x \le 10;\; 0 \le y \le 9$). Số người chở được tối đa là $20x + 10y$, khối lượng hàng tối đa là $0{,}6x + 1{,}5y$ (tấn). Ta có hệ:
$$\begin{cases} 20x + 10y \ge 140 \\ 0{,}6x + 1{,}5y \ge 9 \\ 0 \le x \le 10 \\ 0 \le y \le 9 \end{cases} \Leftrightarrow \begin{cases} 2x + y \ge 14 \\ 2x + 5y \ge 30 \\ 0 \le x \le 10 \\ 0 \le y \le 9 \end{cases} \quad (1).$$

Vẽ các đường thẳng $d_1: 2x + y - 14 = 0$, $d_2: 2x + 5y - 30 = 0$, $x = 0$, $x = 10$, $y = 0$, $y = 9$. Điểm $M(8; 8)$ thỏa mãn hệ $(1)$. Miền nghiệm là tứ giác $ABCD$ (kể cả biên và miền trong) với các đỉnh $A(10; 9)$, $B(10; 2)$, $C(5; 4)$, $D\left(\dfrac{5}{2}; 9\right)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-05-cau3.svg' | relative_url }}" alt="Miền nghiệm tứ giác ABCD của Câu 3">
</figure>

b) Chi phí thuê xe là $f(x; y) = 4x + 3y$ (triệu đồng).

c) Tính giá trị của $f$ tại các đỉnh:
$$f(10; 9) = 67;\quad f(10; 2) = 46;\quad f(5; 4) = 32;\quad f\left(\frac{5}{2}; 9\right) = 37.$$
Vậy $f(x; y)$ đạt giá trị nhỏ nhất bằng $32$ tại $(x; y) = (5; 4)$. Công ty cần thuê $5$ xe loại $A$ và $4$ xe loại $B$ với chi phí thấp nhất là $32$ triệu đồng.

**Câu 4.** *Một gia đình cần tối thiểu $1200$ đơn vị protein và $600$ đơn vị lipit mỗi ngày. Mỗi kg thịt bò chứa $900$ đơn vị protein và $350$ đơn vị lipit; mỗi kg thịt lợn chứa $800$ đơn vị protein và $600$ đơn vị lipit. Gia đình chỉ mua tối đa $1{,}5\text{ kg}$ thịt bò và $1{,}8\text{ kg}$ thịt lợn; giá $1\text{ kg}$ thịt bò là $240$ nghìn đồng và $1\text{ kg}$ thịt lợn là $120$ nghìn đồng. Xác định số kg thịt mỗi loại để chi phí thấp nhất và cao nhất.*

**Lời giải.** Gọi $x, y$ lần lượt là số kg thịt bò và thịt lợn mua mỗi ngày ($0 \le x \le 1{,}5;\; 0 \le y \le 1{,}8$). Ta có hệ bất phương trình:
$$\begin{cases} 900x + 800y \ge 1200 \\ 350x + 600y \ge 600 \\ 0 \le x \le 1{,}5 \\ 0 \le y \le 1{,}8 \end{cases} \Leftrightarrow \begin{cases} 9x + 8y \ge 12 \\ 7x + 12y \ge 12 \\ 0 \le x \le 1{,}5 \\ 0 \le y \le 1{,}8 \end{cases} \quad (1).$$

Chi phí (nghìn đồng) là $F(x; y) = 240x + 120y$.

Vẽ các đường thẳng $d_1: 9x + 8y - 12 = 0$, $d_2: 7x + 12y - 12 = 0$, $x = 0$, $x = 1{,}5$, $y = 0$, $y = 1{,}8$. Điểm $M(1; 1)$ thỏa mãn hệ $(1)$. Miền nghiệm là ngũ giác $ABCDE$ (kể cả biên và miền trong).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-05-cau4.svg' | relative_url }}" alt="Miền nghiệm ngũ giác ABCDE của Câu 4">
</figure>

Tọa độ các đỉnh: $A\left(\dfrac{12}{13}; \dfrac{6}{13}\right)$, $B\left(\dfrac{3}{2}; \dfrac{1}{8}\right)$, $C(1{,}5; 1{,}8)$, $D(0; 1{,}8)$, $E(0; 1{,}5)$. Tính $F(x; y)$ tại các đỉnh:
$$F\left(\frac{12}{13}; \frac{6}{13}\right) = \frac{3600}{13} \approx 276{,}92;\quad F\left(\frac{3}{2}; \frac{1}{8}\right) = 375;\quad F(1{,}5; 1{,}8) = 576;$$
$$F(0; 1{,}8) = 216;\quad F(0; 1{,}5) = 180.$$

Vậy $F(x; y)$ nhỏ nhất bằng $180$ nghìn đồng khi mua $1{,}5\text{ kg}$ thịt lợn ($x = 0, y = 1{,}5$); lớn nhất bằng $576$ nghìn đồng khi mua $1{,}5\text{ kg}$ thịt bò và $1{,}8\text{ kg}$ thịt lợn.

## Bài tập tương tự

**1.** Biểu diễn miền nghiệm của hệ bất phương trình
$$\begin{cases} y - 2x \le 2 \\ y \le 4 \\ x \le 5 \\ x + y \ge -1 \end{cases}$$
trên mặt phẳng tọa độ. Từ đó tìm giá trị lớn nhất và giá trị nhỏ nhất của $F(x; y) = -x - y$.

**2.** Một công ty dự chi tối đa $160$ triệu đồng/tháng để quảng cáo sản phẩm mới trên đài phát thanh và truyền hình. Hiệu quả quảng cáo trên truyền hình gấp $8$ lần trên đài phát thanh cho cùng thời lượng. Đài phát thanh nhận tối đa $900$ giây/tháng với giá $80$ nghìn đồng/giây; đài truyền hình nhận tối đa $360$ giây/tháng với giá $400$ nghìn đồng/giây. Cần đặt thời lượng quảng cáo mỗi kênh như thế nào để đạt hiệu quả cao nhất?

**3.** Một hộ nông dân trồng cà phê và ca cao trên diện tích $10\text{ ha}$. Trồng cà phê cần $20$ công/ha và thu $10\,000\,000$ đồng/ha; trồng ca cao cần $30$ công/ha và thu $12\,000\,000$ đồng/ha. Biết tổng số công trồng cà phê không quá $100$ công và trồng ca cao không quá $180$ công, hỏi cần trồng mỗi loại bao nhiêu ha để thu nhiều tiền nhất?

**4.** Một người trưởng thành cần tối thiểu $180\text{ g}$ protein và $60\text{ g}$ chất béo mỗi ngày. Trong $100\text{ g}$ trứng có $20\text{ g}$ protein và $10\text{ g}$ chất béo; trong $100\text{ g}$ cá có $24\text{ g}$ protein và $12\text{ g}$ chất béo. Một gia đình gồm $4$ người trưởng thành mỗi ngày mua tối đa $15$ quả trứng (trung bình $60\text{ g}$/quả, giá $5000$ đồng/quả) và $3{,}5\text{ kg}$ cá (giá $80\,000$ đồng/kg). Xác định số trứng và số kg cá để chi phí thấp nhất và cao nhất.
