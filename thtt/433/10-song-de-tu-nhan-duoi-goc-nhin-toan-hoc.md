---
layout: thtt_article
title: "Song đề tù nhân dưới góc nhìn toán học"
slug: "10-song-de-tu-nhan-duoi-goc-nhin-toan-hoc"
section: "Toán học với Đời sống"
author: "Phan Thanh Quang (TP. Hồ Chí Minh)"
issue: 433
month: "7"
year: 2013
magazine_pages: "29, tiếp tr. 9"
pages: "29, 9"
lang: vi
permalink: /thtt/433/10-song-de-tu-nhan-duoi-goc-nhin-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/photos/header-toan-hoc-doi-song.webp' | relative_url }}" alt="Toán học với Đời sống — Song đề tù nhân dưới góc nhìn toán học">
</figure>

Song đề tù nhân nổi tiếng từ cuối Thế kỉ XIX, nay lại được nhắc đến trong lĩnh vực di truyền học, khi xét đến cơ chế của sự chọn lọc tự nhiên.

Giả sử hai người $A$ và $B$ bị tình nghi vì cùng một tội, bị giam ở hai phòng khác nhau, không thể liên hệ với nhau được. Người xét hỏi $A$ và $B$ (hoặc $B$ và $A$) liên tiếp nhau yêu cầu mỗi người quyết định sự lựa chọn theo luật giảm án sau đây:
- Nếu $A$ và $B$ không tố cáo lẫn nhau (thông đồng nhau) thì mỗi người được giảm $3$ năm tù.
- Nếu $A$ và $B$ tố cáo lẫn nhau thì mỗi người được giảm $1$ năm tù.
- Nếu $A$ tố cáo $B$ mà $B$ không tố cáo $A$ thì $A$ được giảm $5$ năm tù, còn $B$ không được giảm năm nào. Ngược lại, nếu $B$ tố cáo $A$ mà $A$ không tố cáo $B$ thì $B$ được giảm $5$ năm tù, còn $A$ không được giảm năm nào.

Vậy họ chọn giải pháp nào là tối ưu?

**Bảng 1** *(Số năm giảm tù của $A$ / của $B$)*

| $A \setminus B$ | Không tố cáo | Tố cáo |
| :--- | :---: | :---: |
| **Không tố cáo** | $3 / 3$ | $0 / 5$ |
| **Tố cáo** | $5 / 0$ | $1 / 1$ |

Trong Bảng 1 những tù nhân xem như những người tham gia một trò chơi (người chơi), mỗi chiến lược (tố cáo, hay không tố cáo) đem lại một lợi ích (số năm giảm tù) tùy theo chiến lược của người kia.

Nếu tố cáo, người đó sẽ được giảm $5$ năm (hoặc $1$ năm tù), tùy theo người kia không tố cáo (hoặc tố cáo). Nếu không tố cáo, người đó sẽ được giảm $3$ năm (hoặc $0$ năm tù), tùy theo người kia không tố cáo (hoặc tố cáo).

Vậy thì, chiến lược cá nhân tốt hơn là tố cáo. Nhưng oái oăm ở chỗ nếu cả hai cùng tố cáo thì không lợi bằng họ có thể thông đồng nhau để không tố cáo lẫn nhau. Mâu thuẫn này là gốc của song đề.

Trong thực tế, chiến lược tố cáo (chủ động) đem lại lợi ích lớn hơn chiến lược không tố cáo (bị động). Do đó trong cơ chế chọn lọc tự nhiên, chiến lược này được sinh vật "chọn lựa".

**Bảng 2** *(Tổng số năm giảm tù của $A$ / của $B$ sau $10$ lần xét hỏi)*

| $A \setminus B$ | Chiến lược $Z$ | Chiến lược $T$ |
| :--- | :---: | :---: |
| **Chiến lược $Z$** | $30 / 30$ | $9 / 14$ |
| **Chiến lược $T$** | $14 / 9$ | $10 / 10$ |

Giả sử trong $10$ lần xét hỏi $A$, $10$ lần xét hỏi $B$ luân phiên nhau hai người bị bắt $A$ và $B$ sử dụng chiến lược $Z$ và chiến lược $T$ (Bảng 2) như sau:
- **Chiến lược $T$:** Cả $10$ lần xét hỏi đều áp dụng chiến lược tố cáo.
- **Chiến lược $Z$:** Lần đầu áp dụng chiến lược không tố cáo, $9$ lần sau áp dụng chiến lược giống như chiến lược mà đối phương đã áp dụng ngay trước lần đó. (Giả sử mỗi tù nhân biết được rằng trong lần xét hỏi trước đó người kia có tố cáo mình hay không).

Sau $10$ lần xét hỏi, ta thấy:
- Nếu cả $A$ và $B$ đều áp dụng chiến lược $Z$ (nghĩa là cả $10$ lần $A$ và $B$ đều không tố cáo nhau) thì số năm giảm tù của $A$ và $B$ đều là $3 \times 10 = 30$.
- Nếu $A$ áp dụng chiến lược $Z$, còn $B$ áp dụng chiến lược $T$ thì số năm giảm tù của $A$ là $0 + 9 \times 1 = 9$, và số năm giảm tù của $B$ là $5 + 9 \times 1 = 14$.
- Tương tự nếu $A$ áp dụng chiến lược $T$, còn $B$ áp dụng chiến lược $Z$ thì $A$ được giảm $14$ năm tù, $B$ được giảm $9$ năm tù.
- Nếu cả $A$ và $B$ đều áp dụng chiến lược $T$ thì số năm giảm tù của $A$ và $B$ đều là $1 \times 10 = 10$.

Như vậy, theo luật giảm án trên khi họ cùng nhau áp dụng chiến lược $Z$ thì số năm giảm án là nhiều nhất. Do đó chiến lược $Z$ được áp dụng ưu tiên trong chọn lọc tự nhiên.
