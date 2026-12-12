---
layout: thtt_article
title: "Về xuất xứ và các phiên bản của bài toán Trăm trâu trăm cỏ (Tiếp theo)"
issue: 510
volume: 56
month: "12"
year: 2019
section: "Lịch sử Toán học"
author: "Đoàn Thị Lệ, Tạ Duy Phượng, Cung Thị Kim Thành, Phan Ánh Tuyết"
pages: "33–36"
permalink: /thtt/510/ve-xuat-xu-va-cac-phien-ban-cua-bai-toan-tram-trau-tram-co-tiep-theo/
lang: vi
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/510/photos/header-lich-su-toan-hoc.webp' | relative_url }}" alt="Mục Lịch sử Toán học">
</figure>

*Đoàn Thị Lệ* (National Tsing-Hua University, Taiwan), *Tạ Duy Phượng* (Viện Toán học), *Cung Thị Kim Thành*, *Phan Ánh Tuyết* (Thạc sĩ Hán Nôm)

*(Tiếp theo kì trước)*

### 3. Bài toán dạng *Trăm trâu trăm cỏ* trong các sách toán Việt Nam

Dạng toán *Trăm trâu trăm cỏ* đã xuất hiện sớm trong nền toán học cổ truyền Việt Nam, nổi bật nhất là trong bộ *Toán pháp đại thành* của Tiến sĩ Lương Thế Vinh [5].

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/photos/photo-toan-phap-dai-thanh.webp' | relative_url }}" alt="Trang đầu của Toán pháp đại thành ghi Tiến sĩ Lương Thế Vinh trứ">
  <figcaption>Trang đầu của <em>Toán pháp đại thành</em> có ghi: Tiến sĩ Lương Thế Vinh trứ (biên soạn).</figcaption>
</figure>

**Bài 12** (*Lương Thế Vinh, Toán pháp đại thành* [5]). Số voi, ngựa và dê cộng lại được $1000$. Nuôi một con voi cần $9$ người, chăm một con ngựa cần $3$ người, mỗi người chăn $20$ con dê. Tổng số người cũng là $1000$. Hỏi có bao nhiêu voi, ngựa, dê và bao nhiêu người nuôi mỗi loại?

**Lời giải (theo ngôn ngữ hiện đại).** Gọi số voi, ngựa, dê lần lượt là $x, y, z \in \mathbb{N}$. Ta có hệ phương trình:
$$\begin{cases} x + y + z = 1000, \\ 9x + 3y + \dfrac{z}{20} = 1000 \end{cases} \iff \begin{cases} y + z = 1000 - x, \\ 60y + z = 20000 - 180x. \end{cases}$$
Trừ hai phương trình theo vế:
$$59y = 19000 - 179x \implies y = 322 - 3x + \frac{2(1 - x)}{59}.$$
Vì $x, y \in \mathbb{Z}$ nên $1 - x = 59k$ ($k \in \mathbb{Z}$), suy ra:
$$x = 1 - 59k, \qquad y = 319 + 179k, \qquad z = 680 - 120k.$$
Điều kiện $0 \le x, y, z \le 1000$ cho $-\frac{319}{179} \le k \le \frac{1}{59}$, tức là $k \in \{0, -1\}$:
- Với $k = 0$: $(x, y, z) = (1, 319, 680)$, tương ứng cần $9$ người chăn voi, $957$ người chăn ngựa và $34$ người chăn dê.
- Với $k = -1$: $(x, y, z) = (60, 140, 800)$, tương ứng cần $540$ người chăn voi, $420$ người chăn ngựa và $40$ người chăn dê.

*Nhận xét:* *Toán pháp đại thành* chỉ nêu một đáp số là $(60, 140, 800)$. Theo khảo cứu của A. Volkov [3], bộ tham số $(a = 9, b = 3, c = 20, N = 1000)$ cùng hình ảnh "voi trận" trong sách Việt Nam không thấy xuất hiện ở bất kì tác phẩm trung đại nào khác trên thế giới, thể hiện dấu ấn địa phương và tính sáng tạo độc lập của Lương Thế Vinh.

**Bài 13** (*Em đi chợ phiên*). Bài toán thơ *Em đi chợ phiên* được ghi nhận lần đầu trong sách chữ Hán–Nôm *Ý Trai toán pháp nhất đắc lục* của Ý Trai Nguyễn Hữu Thận (khởi thảo 1812, hoàn thành 1829, Quyển 7, trang 178) [4]:

> Nàng bây lịch sự, quê chợ đều khan.  
> Yêu gửi một tiền, mua trăm trái tốt.  
> Cam ba đồng một, quýt một đồng năm.  
> Thanh yên tươi tốt, năm đồng một trái.  
> Tiền không dư lại, trái chẳng thiếu đi  
> Nên đấng nữ nhi, sánh trang quân tử.

**Lời giải.** Quy đổi $1\text{ tiền} = 60\text{ đồng}$. Gọi số cam, thanh yên và quýt lần lượt là $x, y, z \in \mathbb{N}$. Hệ phương trình:
$$\begin{cases} x + y + z = 100, \\ 3x + 5y + \dfrac{z}{5} = 60 \end{cases}$$
có nghiệm nguyên không âm duy nhất là $x = 4$ (cam), $y = 6$ (thanh yên), $z = 90$ (quýt), trùng khớp với kết quả Nguyễn Hữu Thận đã trình bày.

**Bài 13b** (*Phiên bản lưu truyền ở Quảng Trị theo Lương An* [1]). Gửi một quan tiền ($1\text{ quan} = 100\text{ đồng trụ}$) mua trăm quả gồm cam ($3$ đồng/quả), quýt ($1$ đồng $5$ quả) và thanh yên ($5$ đồng/quả):
$$\begin{cases} x + y + z = 100, \\ 3x + \dfrac{y}{5} + 5z = 100. \end{cases}$$
Hệ có hai nghiệm nguyên không âm (theo thứ tự cam, thanh yên, quýt) là $(20, 5, 75)$ và $(12, 8, 80)$ (bản của Lương An thiếu nghiệm $(12, 8, 80)$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/photos/photo-ca-dao-toan-hoc.webp' | relative_url }}" alt="Tờ bìa sách Ca dao toán học của Đào Trọng Đủ (1950)">
  <figcaption>Tờ bìa cuốn <em>Ca dao toán học</em> (Đào Trọng Đủ, 1950).</figcaption>
</figure>

**Bài 13c** (*Đào Trọng Đủ, Ca dao toán học* [2], Bài 61, tr. 100). Cam $3$ đồng một quả, quýt $1$ đồng $3$ quả, thanh trà $2$ đồng một quả; trăm đồng mua trăm trái:
$$\begin{cases} x + y + z = 100, \\ 3x + \dfrac{y}{3} + 2z = 100. \end{cases}$$
Hệ có $6$ nghiệm nguyên không âm: $(0, 60, 40)$, $(5, 63, 32)$, $(10, 66, 24)$, $(15, 69, 16)$, $(20, 72, 8)$, $(25, 75, 0)$ (bản của Đào Trọng Đủ bỏ sót hai nghiệm biên $(0, 60, 40)$ và $(25, 75, 0)$).

**Bài 14** (*Trăm trâu trăm cỏ trong Ca dao toán học* [2]).

> Trâu đứng ăn năm, trâu nằm ăn ba  
> Lụ khụ trâu già, ba con một bó  
> Trăm con ăn cỏ, trăm bó no nê  
> Hỏi đến giản đề, ngô nghê như điếc.

Hệ phương trình tương ứng có $4$ nghiệm nguyên không âm: $(0, 25, 75)$, $(4, 18, 78)$, $(8, 11, 81)$, $(12, 4, 84)$ (bản in năm 1950 chỉ liệt kê $3$ nghiệm dương, thiếu $(0, 25, 75)$).

**Bài 15** (*Đề thi Đại học môn Toán, 1976*). Có $100$ điện trở gồm ba loại $5\,\Omega$, $3\,\Omega$ và $\frac{1}{3}\,\Omega$ mắc nối tiếp. Hỏi có bao nhiêu cách chọn để tổng điện trở bằng $100\,\Omega$? (Đây chính là phiên bản vật lí hóa của bài toán *Trăm trâu trăm cỏ*.)

### 4. Đôi lời kết

Chuỗi phiên bản từ cổ chí kim cho thấy phải mất hàng nghìn năm nhân loại mới đi từ phép *thử dần* đến phương pháp đại số hiện đại giải hệ phương trình Diophantine bậc nhất. Việc khảo cứu đúng xuất xứ văn bản gốc cũng giúp tránh những trích dẫn sai lệch (chẳng hạn nhận định thiếu cơ sở cho rằng *Toán pháp đại thành* thế kỉ XV đã chép nguyên văn bài thơ *Trăm trâu trăm cỏ*).

### Tài liệu dẫn

1. Lương An, *Nguyễn Hữu Thận (1757–1831)*, trong *Danh nhân Bình Trị Thiên* (Tập I), NXB Thuận Hóa, Huế, 1986, tr. 106–126.
2. Đào Trọng Đủ, *Ca dao toán học*, Nhà sách Vĩnh Bảo, Sài Gòn, 1950.
3. A. Volkov, *On the origins of the Toan phap dai thanh*, trong *From China to Paris: 2000 years transmission of mathematical ideas*, Stuttgart, 2002, pp. 369–410.
4. Nguyễn Hữu Thận, *Ý Trai toán pháp nhất đắc lục* (1829), Thư viện Viện Nghiên cứu Hán Nôm (A.1336; VHv.1184; A.982; A.1336/a).
5. Lương Thế Vinh, *Toán pháp đại thành*, Thư viện Viện Nghiên cứu Hán Nôm (A.2931).
