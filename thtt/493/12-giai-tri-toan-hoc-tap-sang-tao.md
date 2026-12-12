---
layout: thtt_article
title: "Tập sáng tạo"
slug: 12-giai-tri-toan-hoc-tap-sang-tao
section: "Giải trí toán học"
author: "Nguyễn Xuân Phan (GV THCS Lê Quý Đôn, Hải Dương)"
issue: 493
month: "07"
year: 2018
magazine_pages: "38, 42"
pages: [40, 44]
lang: vi
permalink: /thtt/493/12-giai-tri-toan-hoc-tap-sang-tao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/header-vui-hoc-toan.webp' | relative_url }}" alt="Chuyên mục Vui học Toán">
</figure>

Chúng ta cùng nhìn lại bài toán cổ sau:

> *Vừa gà vừa chó*
> *Bó lại cho tròn*
> *Ba mươi sáu con*
> *Một trăm chân chẵn.*
> *Hỏi có bao nhiêu con gà, bao nhiêu con chó?*

Với vốn kiến thức đại số của lớp 8 và lớp 9, ai cũng biết giải bài toán trên bằng hai cách: **Cách 1** là: lập phương trình bậc nhất một ẩn và **Cách 2** là: lập hệ hai phương trình bậc nhất hai ẩn, tìm được số con *gà* là $22$, số con *chó* là $14$.

Với ý thức tìm tòi, sáng tạo, ta hãy tìm thêm các cách giải mới cho bài toán. Thực tế, có những lúc con chó chỉ đi đứng bằng hai chân sau, còn hai chân trước không tiếp đất nên có bạn đề xuất:

**Cách 3.** Giả sử tất cả các con *gà* và *chó* đều đi đứng đúng bằng hai chân.

Khi đó số chân *gà* và chân *chó* tiếp đất là $36 \times 2 = 72$ nên số chân *chó* không tiếp đất là $100 - 72 = 28$. Vậy số con *chó* là: $28 : 2 = 14$, số con *gà* là: $36 - 14 = 22$.

Áp dụng mẹo trên, nhưng mạnh dạn hơn, ta có:

**Cách 4.** Ta tưởng tượng mỗi con *gà* cũng có $4$ chân và tất cả các con *gà* và *chó* đều đi đứng đúng bằng $4$ chân, thì số chân *gà* và *chó* là: $36 \times 4 = 144$.

Vậy số chân dư ra là $144 - 100 = 44$. Do đó số con *gà* là $44 : 2 = 22$, số con *chó* là $36 - 22 = 14$.

Từ cách 3 và cách 4 ta có thể tưởng tượng *gà* và *chó* là động vật đi đứng bằng **3 chân**? Khi thực tế *gà* có đúng 2 chân, *chó* có đúng 4 chân! Tưởng tượng, giả thiết tạm là một sáng tạo, mục tiêu là giải được bài toán! Ta có:

**Cách 5.** Giả sử mỗi con *gà* "mượn thêm" một chân, mỗi con *chó* "cho đi" một chân, khi đó mỗi con *gà* và con *chó* có đúng 3 chân. Vậy $36$ con có số chân là $36 \times 3 = 108$, nhiều hơn so với thực tế là $108 - 100 = 8$ chân. Nên số chân "mượn thêm" nhiều hơn số chân "cho đi" là $8$ chân, hay số *gà* nhiều hơn số *chó* là $8$ con. Số con *chó* là $(36 - 8) : 2 = 14$. Số con *gà* là $36 - 14 = 22$.

Tư duy tương tự như thế, nhưng phù hợp với thực tế hơn ta có:

**Cách 6.** Vì tổng số con *gà* và con *chó* là một số chẵn: $36$ con. Ta hãy xếp đôi: 1 con *gà* và 1 con *chó* cho đến hết, nếu số con *chó* và số con *gà* không bằng nhau thì sẽ có một số đôi: *gà* với *gà* hoặc *chó* với *chó*.

Rõ ràng nếu số con *gà* và số con *chó* bằng nhau thì phải có số chân là: $(36 : 2) \times 6 = 108 > 100$, điều này trái với đề bài. Số chân nhiều hơn thực tế là $8$ nên số con *gà* nhiều hơn số con *chó*, có $4$ đôi *gà* với *gà*, do đó số *gà* nhiều hơn số *chó* là $8$ con, suy ra số con *chó* là $(36 - 8) : 2 = 14$, số con *gà* là $36 - 14 = 22$.

Mạnh dạn hơn nữa, mở rộng ta có bài toán mới:

> *Vừa gà vừa chó*
> *Bó lại cho tròn*
> *Một trăm chân chẵn.*
> *Hỏi có bao nhiêu con gà? bao nhiêu con chó?*

Không phải suy nghĩ lâu, ta có phương trình $2x + 4y = 100$, trong đó $x$ là số con *gà*, $y$ là số con *chó* với điều kiện $x, y \in \mathbb{N}; x \le 50; y \le 25$, từ đó có $x = 50 - 2y$. Vậy có bảng nghiệm sau:

| $y$ | $0$ | $1$ | $2$ | $\dots$ | **$14$** | $15$ | $16$ | $17$ | $\dots$ | $23$ | $24$ | $25$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $x = 50 - 2y$ | $50$ | $48$ | $46$ | $\dots$ | **$22$** | $20$ | $18$ | $16$ | $\dots$ | $4$ | $2$ | $0$ |
| $x + y$ | $50$ | $49$ | $48$ | $\dots$ | **$36$** | $35$ | $34$ | $33$ | $\dots$ | $27$ | $26$ | $25$ |

Như thế ta được đủ nghiệm và nhiều bài toán mới, vui hơn. Bài toán cổ chỉ là một trường hợp. Một chút sáng tạo, một niềm vui nhỏ. Ta thêm hiểu, thêm nhớ:

> *Mệnh đề $A$ kéo theo $B$*
> *Là quy tắc luận say mê ở đời*
> *Học một vận dụng hơn mười*
> *Quy luật nhân quả mỉm cười với ai.*

Bây giờ, chúc các bạn giải thành công bằng nhiều cách sáng tạo bài toán quen thuộc:

> *Quýt cam mười bảy quả tươi*
> *Đem chia cho một trăm người cùng vui*
> *Chia ba mỗi quả quýt rồi*
> *Còn cam mỗi quả chia mười vừa xinh*
> *Trăm người trăm miếng ngọt lành*
> *Quýt cam mỗi loại tính rành là bao?*
